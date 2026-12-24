"""Chinese offline writing desk. Only the worker thread calls duo.write."""
import queue
import secrets
import threading
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

from duo import write

MODES = {
    "Baihe  ·  新权重": "direct",
    "同题对照  ·  左旧右新": "compare",
    "Baihe  ·  旧权重": "before",
    "英文起草 → 中文翻译": "english",
    "英译中": "translate",
}
TITLES = {
    "direct": ("对照栏", "新权重"),
    "compare": ("旧权重", "新权重"),
    "before": ("对照栏", "旧权重"),
    "english": ("英文原稿", "中文译稿"),
    "translate": ("英文原文", "中文译文"),
}
ENGLISH_EXAMPLE = (
    '“You kept the key?” Lin asked. Mei slipped it into her palm. '
    '“I kept hoping you would come home.”'
)
MAX_SEED = 4294967294
BG, PAPER, INK = "#F4F3EE", "#FFFEFB", "#24372F"
ACCENT, SUBTLE, LINE = "#176451", "#526C62", "#D3DDD6"
FONT = "Microsoft YaHei UI"
EXAMPLE = (
    "两个相恋多年的成年女人在雨夜收拾旧公寓。阿澄找到一张没寄出的明信片，"
    "林安伸手把它翻了过来。从她们的对白写起，以阿澄的第一人称续写，"
    "不要解释情绪，只写正文。"
)


def run_job(events, prompt, mode, seed, limit, boost=True):
    def progress(text):
        events.put(("status", text))
    try:
        result = write(prompt, mode, seed, limit, progress, boost=boost)
        draft = prompt if mode == "translate" else (result.get("draft") or "")
        final = result.get("final") or ""
        warning = (result.get("warning") or "").strip()
        if not draft.strip() and not final.strip():
            raise ValueError(warning or "没有生成正文，请换一个种子或调整要求后重试。")
        events.put(("result", (mode, draft, final, warning)))
    except Exception as error:
        events.put(("error", str(error) or type(error).__name__))


class Desk:
    def __init__(self, root):
        self.root = root
        self.events = queue.Queue()
        self.running = False
        self.output = {}
        self.headers = {}
        self.titles = dict(zip(("draft", "final"), TITLES["direct"]))
        root.title("Baihe  ·  本地写作台")
        root.configure(bg=BG)
        root.geometry(f"{min(960, root.winfo_screenwidth()-48)}x{min(800, root.winfo_screenheight()-86)}")
        root.minsize(670, 510)
        root.columnconfigure(0, weight=1)
        root.rowconfigure(2, weight=1, minsize=78)
        root.rowconfigure(5, weight=3, minsize=118)
        root.option_add("*TCombobox*Listbox.font", (FONT, 10))

        def strip(row, pady=0):
            frame = tk.Frame(root, bg=BG)
            frame.grid(row=row, column=0, sticky="ew", padx=18, pady=pady)
            return frame

        def label(frame, text, big=False):
            item = tk.Label(frame, text=text, bg=BG, fg=INK if big else SUBTLE,
                            font=(FONT, 15, "bold") if big else (FONT, 10))
            item.pack(side="left")
            return item

        def button(frame, text, action, primary=False):
            widget = tk.Button(frame, text=text, command=action, relief="flat",
                               fg="white" if primary else ACCENT,
                               bg=ACCENT if primary else "#E3EBE4",
                               activebackground="#C6DFD4", activeforeground=INK,
                               font=(FONT, 10, "bold"), cursor="hand2", borderwidth=0,
                               padx=11, pady=5)
            widget.pack(side="right", padx=(6, 0))
            return widget

        def editor(frame, row, lines, padx=0):
            card = tk.Frame(frame, bg=PAPER, highlightbackground=LINE,
                            highlightcolor=ACCENT, highlightthickness=1)
            card.grid(row=row, column=0, sticky="nsew", padx=padx)
            text = tk.Text(card, wrap="char", width=1, height=lines, padx=12, pady=9,
                           fg=INK, bg=PAPER, insertbackground=ACCENT, relief="flat",
                           spacing1=2, spacing3=3, font=(FONT, 11), undo=False,
                           selectbackground="#C1E4D6", selectforeground=INK)
            scroll = ttk.Scrollbar(card, command=text.yview)
            scroll.pack(side="right", fill="y")
            text.configure(yscrollcommand=scroll.set)
            text.pack(fill="both", expand=True)
            return text

        head = strip(0, (10, 7))
        label(head, "Baihe  ·  本地写作台", True)
        self.mode = ttk.Combobox(head, values=tuple(MODES), state="readonly",
                                 width=22, font=(FONT, 10))
        self.mode.current(tuple(MODES.values()).index("english"))
        self.mode.bind("<<ComboboxSelected>>", self.change_mode)
        self.mode.pack(side="right", padx=1, ipady=3)
        tk.Label(head, text="模式   ", font=(FONT, 10), bg=BG, fg=SUBTLE).pack(side="right")

        brief = strip(1, (0, 5))
        self.brief = label(brief, "写作要求与前文")
        self.example = button(brief, "填入示例", self.fill_example)
        self.boost = tk.BooleanVar(root, value=True)
        self.boost_control = tk.Checkbutton(
            brief, text="词汇增强（仅成人亲密题材，可关闭）", variable=self.boost,
            bg=BG, fg=ACCENT, activebackground=BG, activeforeground=ACCENT,
            selectcolor=PAPER, font=(FONT, 10), cursor="hand2")
        self.boost_control.pack(side="right", padx=6)
        self.prompt = editor(root, 2, 4, 18)
        self.prompt.configure(undo=True, maxundo=100)
        self.prompt.focus_set()

        bar = strip(3, (9, 7))
        self.start = button(bar, "开始写作", self.generate, True)
        label(bar, "种子 ")
        self.seed = ttk.Entry(bar, width=12, font=(FONT, 10))
        self.seed.pack(side="left", ipady=2)
        self.reroll = ttk.Button(bar, text="换一个", width=7, command=self.roll)
        self.reroll.pack(side="left", padx=(5, 14))
        self.roll()
        label(bar, "生成上限 ")
        self.limit = ttk.Spinbox(bar, from_=256, to=1600, increment=64, width=6,
                                 font=(FONT, 10))
        self.limit.set("800")
        self.limit.pack(side="left", ipady=2)
        label(bar, " tokens")

        self.status = label(strip(4, (0, 4)), "Ctrl+Enter 开始写作。选“同题对照”可比较同一要求下的新旧权重。")
        self.status.configure(anchor="w", justify="left")
        self.status.master.bind("<Configure>", lambda e: self.status.configure(wraplength=max(200, e.width - 12)))

        pages = tk.Frame(root, bg=BG)
        pages.grid(row=5, column=0, sticky="nsew", padx=18, pady=(0, 8))
        pages.rowconfigure(0, weight=1)
        for col, name in enumerate(self.titles):
            pages.columnconfigure(col, weight=1, uniform="result")
            panel = tk.Frame(pages, bg=BG)
            panel.grid(row=0, column=col, sticky="nsew",
                       padx=(0, 6) if col == 0 else (6, 0))
            panel.columnconfigure(0, weight=1)
            panel.rowconfigure(1, weight=1)
            actions = tk.Frame(panel, bg=BG)
            actions.grid(row=0, column=0, sticky="ew", pady=(0, 5))
            button(actions, "保存", lambda key=name: self.save(key))
            button(actions, "复制", lambda key=name: self.copy(key))
            self.headers[name] = label(actions, self.titles[name])
            self.output[name] = editor(panel, 1, 10)
            self.output[name].configure(state="disabled")
        self.activity = ttk.Progressbar(root, mode="indeterminate", length=1)
        self.activity.grid(row=6, column=0, sticky="ew", padx=18, pady=(0, 9))
        self.prompt.bind("<Control-Return>", self.generate)
        root.bind("<Control-Return>", self.generate)
        root.bind("<Control-s>", self.save_current)
        root.protocol("WM_DELETE_WINDOW", self.close)
        self.change_mode()

    def has_output(self):
        return any(self.text(key).strip() for key in self.output)

    def save_current(self, event=None):
        self.save("final" if self.text("final").strip() else "draft")
        return "break"

    def change_mode(self, event=None):
        mode = MODES[self.mode.get()]
        self.brief.configure(text={"translate": "待翻译的英文原文", "english": "起草要求与前文"}.get(
            mode, "写作要求与前文"))
        self.start.configure(text={"translate": "开始翻译", "english": "起草并翻译",
                                   "compare": "开始对照"}.get(mode, "开始写作"))
        self.prompt.configure(wrap="word" if mode == "translate" else "char")
        # Never relabel text produced by the previous run.
        if not self.has_output():
            self.titles["draft"], self.titles["final"] = TITLES[mode]
            for key in self.headers:
                self.headers[key].configure(text=self.titles[key])
            self.status.configure(text={
                "translate": "粘贴英文原文，按 Ctrl+Enter 翻译成中文。",
                "english": "可用中文描述情节。先起草英文原稿，再翻译成中文。",
                "compare": "用相同的要求和种子比较新旧权重。",
            }.get(mode, "Ctrl+Enter 开始写作。"))

    def roll(self):
        self.seed.delete(0, "end")
        self.seed.insert(0, str(secrets.randbelow(MAX_SEED + 1)))

    def fill_example(self):
        if self.prompt.get("1.0", "end-1c").strip():
            if not messagebox.askyesno("填入示例", "要用示例替换当前要求和前文吗？"):
                return
        self.prompt.edit_separator()
        self.prompt.delete("1.0", "end")
        self.prompt.insert("1.0", ENGLISH_EXAMPLE if MODES[self.mode.get()] == "translate" else EXAMPLE)
        self.prompt.edit_separator()
        self.prompt.focus_set()

    def busy(self, state):
        self.running = state
        for widget in (self.start, self.prompt, self.seed, self.reroll, self.limit, self.example, self.boost_control):
            widget.configure(state="disabled" if state else "normal")
        self.mode.configure(state="disabled" if state else "readonly")
        if state:
            self.activity.start(16)
        else:
            self.activity.stop()

    def generate(self, event=None):
        if self.running:
            return "break"
        prompt = self.prompt.get("1.0", "end-1c").strip()
        if not prompt:
            self.status.configure(text="请粘贴英文原文。" if MODES[self.mode.get()] == "translate" else "请填写写作要求，也可以先试试示例。")
            self.prompt.focus_set()
            return "break"
        try:
            seed, limit = int(self.seed.get()), int(self.limit.get())
            if not (0 <= seed <= MAX_SEED and 256 <= limit <= 1600):
                raise ValueError
        except ValueError:
            messagebox.showinfo("检查参数", "种子为 0 至 4294967294 的整数，生成上限为 256 至 1600。")
            return "break"
        if self.has_output() and not messagebox.askyesno(
                "重新生成", "生成新内容后将替换当前结果。要继续吗？"):
            return "break"
        self.busy(True)
        self.status.configure(text="正在加载本地模型…")
        threading.Thread(target=run_job, args=(self.events, prompt, MODES[self.mode.get()],
                                                seed, limit, self.boost.get())).start()
        self.root.after(100, self.poll)
        return "break"

    def poll(self):
        while True:
            try:
                kind, data = self.events.get_nowait()
            except queue.Empty:
                self.root.after(100, self.poll)
                return
            if kind == "status":
                self.status.configure(text=data)
                continue
            self.busy(False)
            if kind == "error":
                self.status.configure(text=f"已保留原有内容。{data}")
                messagebox.showerror("未能完成写作", data)
                return
            mode, draft, final, warning = data
            self.titles["draft"], self.titles["final"] = TITLES[mode]
            self.output["draft"].configure(wrap="word" if mode in ("english", "translate") else "char")
            self.show("draft", draft)
            self.show("final", final)
            if warning:
                message = f"提示  ·  {warning}"
            elif not final.strip():
                message = f"右侧未生成正文，已保留左侧{self.titles['draft']}。"
            elif mode in ("english", "translate"):
                message = "翻译完成，可左右对照。" if draft.strip() else "中文译稿已生成。"
            elif mode == "compare":
                message = "左侧为旧权重，右侧为新权重。" if draft.strip() else "本次仅新权重生成了正文。"
            else:
                message = "生成完成，正文在右侧。"
            self.status.configure(text=message + "   Ctrl+S 保存" + ("右侧" if final.strip() else "左侧") + "正文。")
            return

    def show(self, name, value):
        widget = self.output[name]
        widget.configure(state="normal")
        widget.delete("1.0", "end")
        widget.insert("1.0", value)
        widget.yview_moveto(0)
        widget.configure(state="disabled")
        title = self.titles[name]
        self.headers[name].configure(text=f"{title}  ·  {len(value)} 字符" if value else title)

    def text(self, name):
        return self.output[name].get("1.0", "end-1c")

    def copy(self, name):
        text = self.text(name)
        name = self.titles[name]
        if not text.strip():
            self.status.configure(text=f"{name}栏暂无正文。")
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(text)
        self.status.configure(text=f"已复制{name}。")

    def save(self, name):
        text = self.text(name)
        name = self.titles[name]
        if not text.strip():
            self.status.configure(text=f"{name}栏暂无正文。")
            return
        path = filedialog.asksaveasfilename(title=f"保存{name}", defaultextension=".txt",
            initialfile=f"Baihe-{name}.txt", filetypes=[("UTF-8 文本", "*.txt"), ("Markdown", "*.md")])
        if path:
            try:
                Path(path).write_text(text, encoding="utf-8")
                self.status.configure(text=f"已保存{name}。")
            except OSError as error:
                messagebox.showerror("保存失败", str(error))

    def close(self):
        if self.running:
            messagebox.showinfo("正在写作", "请等本次生成结束后再关闭，模型会在完成后自动释放。")
            return
        if self.has_output() and not messagebox.askyesno(
                "退出写作台", "关闭后不会自动保存内容。确定退出吗？"):
            return
        self.root.destroy()


if __name__ == "__main__":
    window = tk.Tk()
    Desk(window)
    window.mainloop()

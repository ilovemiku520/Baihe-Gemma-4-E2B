"""Offline writing desk, UTF-8 drafts and a single visible user message."""
import queue
import threading
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox

from engine import Engine, HOME

BG, INK, ACC, MUTED = '#F5F3ED', '#232E2A', '#225D50', '#516C64'
PAPER, LINE = '#FFFDF9', '#D3DBD4'
CONTEXT = 1250
OPENINGS = [
    ('Wrong number', '写一段三百字左右的现代爱情小说。深夜拨错了一个号码，接电话的却是三年前删掉的那个人。从第一句对白开始，只写正文。'),
    ('Lost property', '写一段爱情小说。失物招领处放着两把一模一样的伞，来领的人都说伞柄上刻的是自己的名字。用第三人称，只写正文。'),
    ('Across the river', '写一段古代爱情小说。渡船开走时，岸上那人终于喊出了藏了许多年的小名。让读者从动作里看出两人的旧事，只写正文。'),
]
NEXT = [
    ('Dialogue', '接下来用几句对白推进。两个人都在说眼前的小事，谁也不肯先提当年的事。'),
    ('Turn', '让一个无意间说漏的细节改变两人的处境，写出听见这句话的人当下的反应。'),
    ('Quiet ending', '把这一幕收在一个让对方会心的小动作上，别替人物解释感情。'),
]
SAMPLE = OPENINGS[0][1]


def user_prompt(brief, manuscript):
    """An empty manuscript sends only the typed brief, without a system message."""
    brief = brief.strip()
    if not manuscript.strip():
        return brief
    return ('续写下面的小说，只写正文。\n' + (brief + '\n' if brief else '')
            + manuscript[-CONTEXT:])


class Desk:
    def __init__(self, root):
        self.root = root
        self.q = queue.Queue()
        self.job = self.engine = None
        self.cancel = threading.Event()
        self.saved = ''
        self.continuing = False
        self.preview_window = None
        root.title('Baihe  0.3    /    Writing desk')
        root.configure(bg=BG)
        root.geometry('%dx%d' % (min(root.winfo_screenwidth() - 75, 980),
                                  min(root.winfo_screenheight() - 90, 790)))
        root.minsize(720, 530)
        root.protocol('WM_DELETE_WINDOW', self.close)

        def strip(**extra):
            w = tk.Frame(root, bg=BG)
            w.pack(fill='x', padx=24, **extra)
            return w

        def label(parent, text, **kw):
            widget = tk.Label(parent, text=text, bg=BG, fg=kw.pop('fg', MUTED),
                              font=kw.pop('font', ('Segoe UI', 10)), **kw)
            widget.pack(side='left')
            return widget

        def button(parent, text, command, highlight=False):
            widget = tk.Button(parent, text=text, command=command,
                               fg='white' if highlight else INK,
                               bg=ACC if highlight else '#E5E9E1',
                               activebackground='#CFDCD3', activeforeground=INK,
                               borderwidth=0, relief='flat', font=('Segoe UI', 10, 'bold'),
                               padx=11, pady=5, cursor='hand2')
            widget.pack(side='right', padx=(6, 0))
            return widget

        def editor(parent, height, expand=True):
            outer = tk.Frame(parent, bg=PAPER, highlightbackground=LINE, highlightthickness=1)
            outer.pack(fill='both', expand=expand, padx=24, pady=5)
            widget = tk.Text(outer, undo=True, autoseparators=True, maxundo=200,
                             wrap='char', height=height, font=('Microsoft YaHei UI', 11),
                             bg=PAPER, fg=INK, insertbackground=ACC, padx=14, pady=10,
                             bd=0, spacing1=2, spacing3=3, selectbackground='#C2DFD4',
                             selectforeground=INK)
            scroll = tk.Scrollbar(outer, command=widget.yview, relief='flat', bd=0)
            scroll.pack(side='right', fill='y')
            widget.configure(yscrollcommand=scroll.set)
            widget.pack(fill='both', expand=True)
            widget.bind('<Control-Return>', self.write_shortcut)
            widget.bind('<Control-s>', self.save_shortcut)
            return widget

        header = strip(pady=(13, 7))
        label(header, 'Baihe', fg=INK, font=('Georgia', 21, 'bold'))
        label(header, '    0.3   /   基础版   ·   Offline')
        button(header, 'Save as…', self.save)
        self.openbtn = button(header, 'Open', self.openfile)
        self.newbtn = button(header, 'New', self.new)

        toolbar = strip(pady=(4, 0))
        self.brief_label = label(toolbar, 'Opening brief', fg=INK, font=('Segoe UI', 10, 'bold'))
        self.preview_btn = button(toolbar, 'View prompt', self.preview)
        self.examples = tk.Menubutton(toolbar, text='Examples  ▾', bg=BG, fg=ACC,
                                      activebackground='#E5E9E1', activeforeground=INK,
                                      font=('Segoe UI', 10, 'bold'), cursor='hand2')
        self.examples.pack(side='right')
        self.menu = tk.Menu(self.examples, tearoff=False)
        self.examples.configure(menu=self.menu)
        self.brief_slot = tk.Frame(root, bg=BG)
        self.brief_slot.pack(fill='x')
        self.opening = editor(self.brief_slot, 3, False)
        self.next_brief = editor(self.brief_slot, 3, False)
        self.next_brief.master.pack_forget()
        self.brief = self.opening
        self.opening.insert('1.0', SAMPLE)
        self.opening.edit_reset()
        h = strip(pady=(5, 0))
        label(h, 'Manuscript', fg=INK, font=('Segoe UI', 10, 'bold'))
        self.context_label = label(h, '')
        self.mode = tk.BooleanVar(value=True)
        self.adapter = tk.Checkbutton(h, text='Use Baihe adapter', font=('Segoe UI', 10),
                                      bg=BG, fg=ACC, activebackground=BG, variable=self.mode)
        self.adapter.pack(side='right')

        # Reserve space for actions before packing the resizable manuscript.
        bar = tk.Frame(root, bg=BG)
        bar.pack(side='bottom', fill='x', padx=24, pady=(6, 14))
        self.runbtn = button(bar, 'Write', self.begin, True)
        self.stopbtn = button(bar, 'Stop', self.stop)
        self.stopbtn['state'] = 'disabled'
        self.status = label(bar, 'Ctrl + Enter to write   ·   Ctrl + S to save')
        self.body = editor(root, 7)
        self.body.bind('<<Modified>>', self.changed)
        self.refresh(force=True)
        self.brief.focus_set()
        root.bind('<Control-Return>', self.write_shortcut)
        root.bind('<Control-s>', self.save_shortcut)
        root.after(60, self.poll)

    def write_shortcut(self, event):
        self.begin()
        return 'break'

    def save_shortcut(self, event):
        self.save()
        return 'break'

    def text(self):
        return self.body.get('1.0', 'end-1c')

    def changed(self, event=None):
        if self.body.edit_modified():
            self.body.edit_modified(False)
            if self.job is None:
                self.refresh()

    def refresh(self, force=False):
        active = bool(self.body.search(r'\S', '1.0', stopindex='end-1c', regexp=True))
        if self.continuing == active and not force:
            return
        self.continuing = active
        self.brief.master.pack_forget()
        self.brief = self.next_brief if active else self.opening
        self.brief.master.pack(fill='both', expand=False, padx=24, pady=5)
        self.brief_label['text'] = 'Next scene  ·  optional' if active else 'Opening brief'
        self.context_label['text'] = (f'    Up to {CONTEXT:,} recent characters' if active else '')
        self.runbtn['text'] = 'Continue' if active else 'Write'
        self.menu.delete(0, 'end')
        for name, sample in NEXT if active else OPENINGS:
            self.menu.add_command(label=name, command=lambda s=sample: self.use_sample(s))

    def use_sample(self, sample):
        self.brief.edit_separator()
        self.brief.delete('1.0', 'end')
        self.brief.insert('1.0', sample)
        self.brief.edit_separator()
        self.brief.focus_set()

    def prompt(self):
        self.refresh()
        return user_prompt(self.brief.get('1.0', 'end-1c'), self.text())

    def preview(self):
        s = self.prompt()
        if self.preview_window is not None and self.preview_window.winfo_exists():
            self.preview_window.destroy()
        popup = self.preview_window = tk.Toplevel(self.root)
        popup.title('Single user message   /   Preview')
        popup.transient(self.root)
        preview = tk.Text(popup, bg=PAPER, fg=INK, font=('Microsoft YaHei UI', 11),
                          wrap='char', height=16, width=58, padx=16, pady=12)
        scroll = tk.Scrollbar(popup, command=preview.yview)
        scroll.pack(side='right', fill='y')
        preview.configure(yscrollcommand=scroll.set)
        preview.pack(fill='both', expand=True)
        preview.insert('1.0', s.strip())
        preview.configure(state='disabled')
        popup.bind('<Escape>', lambda e: popup.destroy())
        popup.grab_set()
        preview.focus_set()

    def save(self):
        path = filedialog.asksaveasfilename(defaultextension='.txt',
            filetypes=[('UTF-8 text', '*.txt'), ('Markdown', '*.md')])
        if not path:
            return False
        try:
            data = self.text()
            Path(path).write_text(data, encoding='utf8')
            self.saved = data
            self.status['text'] = 'Saved  ·  ' + Path(path).name[:32]
            return True
        except OSError as exc:
            messagebox.showerror('Save error', str(exc))
            return False

    def safe(self):
        if self.saved == self.text():
            return True
        answer = messagebox.askyesnocancel('Baihe', 'Save changes before leaving this draft?')
        return self.save() if answer else answer is not None

    def set_draft(self, s):
        for widget, value in ((self.body, s), (self.opening, ''), (self.next_brief, '')):
            widget.delete('1.0', 'end')
            widget.insert('1.0', value)
            widget.edit_reset()
        self.saved = s
        self.body.see('end')
        self.refresh(force=True)
        self.brief.focus_set()
        self.status['text'] = 'Ready   ·   Ctrl + Enter to write'

    def new(self):
        if self.safe():
            self.set_draft('')

    def openfile(self):
        if not self.safe():
            return
        path = filedialog.askopenfilename(filetypes=[('Text files', '*.txt *.md')])
        if not path:
            return
        try:
            data = Path(path).read_text(encoding='utf-8-sig')
        except (OSError, UnicodeError) as exc:
            messagebox.showerror('Use a UTF-8 text file', str(exc))
            return
        self.set_draft(data)

    def busy(self, active):
        for widget in (self.openbtn, self.newbtn, self.brief, self.runbtn,
                       self.adapter, self.body, self.examples, self.preview_btn):
            widget['state'] = 'disabled' if active else 'normal'
        self.stopbtn['state'] = 'normal' if active else 'disabled'

    def begin(self):
        if self.job is not None:
            return
        prompt = self.prompt()
        if not prompt:
            self.status['text'] = 'Enter a brief or choose an example.'
            self.brief.focus_set()
            return
        if len(self.brief.get('1.0', 'end-1c').strip()) > 800:
            messagebox.showinfo('Brief', 'Keep the brief within 800 characters. Paste previous scenes into the manuscript.')
            return
        self.cancel.clear()
        self.status['text'] = 'Loading model…' if self.engine is None else 'Writing…'
        self.body.edit_separator()
        self.busy(True)
        self.inserted = False
        self.job = threading.Thread(target=self.worker,
            args=(prompt, 1.0 if self.mode.get() else 0.0, self.continuing), daemon=True)
        self.job.start()

    def worker(self, prompt, scale, continuing):
        try:
            if self.engine is None:
                self.engine = Engine()
            if not self.cancel.is_set():
                self.q.put(('status', 'Writing…'))
                gen = self.engine.stream(prompt, scale=scale, continuing=continuing)
                try:
                    for piece in gen:
                        if self.cancel.is_set():
                            break
                        if piece:
                            self.q.put(('piece', piece))
                finally:
                    gen.close()
            msg = ('Stopped' if self.cancel.is_set() else 'Length limit  ·  Continue for more'
                   if self.engine.finish == 'length' else 'Ready   ·   Ctrl + Enter to continue')
            self.q.put(('done', msg))
        except Exception as exc:
            if self.engine:
                self.engine.close()
                self.engine = None
            self.q.put(('error', str(exc)))

    def poll(self):
        while not self.q.empty():
            key, value = self.q.get()
            if key == 'piece':
                self.body['state'] = 'normal'
                if not self.inserted and self.continuing:
                    tail = self.body.get('end-3c', 'end-1c')
                    if not tail.endswith('\n\n'):
                        self.body.insert('end', '\n' if tail.endswith('\n') else '\n\n')
                self.body.insert('end', value)
                self.inserted = True
                self.body.see('end')
                self.body['state'] = 'disabled'
            elif key == 'status':
                if not self.cancel.is_set():
                    self.status['text'] = value
            else:
                self.job = None
                self.busy(False)
                self.body.edit_separator()
                if key == 'done' and self.continuing and self.inserted and not self.cancel.is_set():
                    self.next_brief.edit_separator()
                    self.next_brief.delete('1.0', 'end')
                    self.next_brief.edit_separator()
                self.refresh(force=True)
                self.brief.focus_set()
                self.status['text'] = value if key == 'done' else 'Could not write'
                if key == 'error':
                    messagebox.showerror('Baihe', value)
        self.root.after(65, self.poll)

    def stop(self):
        self.cancel.set()
        self.status['text'] = 'Stopping…'

    def close(self):
        if self.job is not None:
            self.stop()
            self.root.after(150, self.close)
            return
        if not self.safe():
            return
        if self.engine:
            self.engine.close()
        self.root.destroy()


if __name__ == '__main__':
    window = tk.Tk()
    desk = Desk(window)
    try:
        window.mainloop()
    finally:
        if desk.engine:
            desk.engine.close()

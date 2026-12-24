"""Test the hidden writing UI with its installed engine and temporary manuscripts."""
import tempfile
import time
import tkinter as tk
from pathlib import Path

from desk import Desk, HOME, SAMPLE, filedialog, messagebox, user_prompt


def main():
    root = tk.Tk()
    root.withdraw()
    w = Desk(root)
    errors = []
    messagebox.showerror = messagebox.showinfo = lambda title, msg: errors.append((title, msg))
    messagebox.askyesnocancel = lambda *args, **kw: None
    root.report_callback_exception = lambda typ, val, tb: errors.append(str(val))

    def pump(timeout=300):
        end = time.monotonic() + timeout
        while w.job is not None:
            root.update()
            if time.monotonic() > end:
                raise TimeoutError('Generation did not return')
            time.sleep(.035)
        root.update()
        assert not errors, errors

    def sent(prompt):
        assert w.engine.record['request']['messages'] == [{'role': 'user', 'content': prompt.strip()}]

    try:
        assert root.state() == 'withdrawn'
        assert w.prompt() == SAMPLE and not w.continuing
        w.menu.invoke(1)
        assert w.prompt() and w.prompt() != SAMPLE
        w.newbtn.invoke()
        assert not w.prompt() and not w.text()
        prefix = '续写下面的小说，只写正文。\n'
        w.body.insert('1.0', '旧段。' + '尾' * 1250)
        root.update()
        assert w.prompt() == prefix + '尾' * 1250
        assert w.continuing and w.brief is w.next_brief
        w.newbtn.invoke()
        assert w.text()  # cancel must keep an unsaved manuscript
        w.set_draft('')
        brief = '用几句对白写两个人在约会快结束时互相试探。'
        w.brief.insert('1.0', brief)
        assert w.prompt() == brief
        assert w.write_shortcut(None) == 'break'
        assert w.job is not None
        pump()
        sent(brief)
        result = w.text()
        assert len(result) > 4, 'No useful opening'
        assert w.brief is w.next_brief and not w.brief.get('1.0', 'end-1c')
        assert w.prompt() == prefix + result[-1250:]
        assert w.opening.get('1.0', 'end-1c') == brief
        print('Single prompt and separate scene briefs OK', flush=True)
        with tempfile.TemporaryDirectory(dir=HOME/'tmp', prefix='ui-check-') as temp:
            path = Path(temp) / '稿一.txt'
            filedialog.asksaveasfilename = lambda **kw: str(path)
            assert w.save() and path.read_text(encoding='utf8') == result
            w.newbtn.invoke()
            assert not w.text()
            filedialog.askopenfilename = lambda **kw: str(path)
            w.openbtn.invoke()
            assert result == w.text() and w.continuing
            direction = '接着写两人走进一家通宵营业的电影院。'
            w.brief.insert('1.0', direction)
            prompt = user_prompt(direction, result)
            assert prompt == prefix + direction + '\n' + result[-1250:]
            assert w.prompt() == prompt and w.mode.get()
            w.runbtn.invoke()
            deadline = time.monotonic() + 240
            while w.job is not None and len(w.text()) < len(result) + 10 and time.monotonic() < deadline:
                root.update()
                time.sleep(.04)
            stopping = w.job is not None
            if stopping:
                w.stopbtn.invoke()
            pump()
            sent(prompt)
            assert w.text().startswith(result) and w.text()[len(result):].strip()
            if stopping:
                assert w.cancel.is_set() and w.status.cget('text') == 'Stopped'
            print('Continue and stop', w.status.cget('text'), flush=True)
            assert w.save() and path.read_text(encoding='utf8') == w.text()
        process = w.engine.p
        w.close()
        assert process.poll() is not None
        print('Saved, opened, continued and exited OK', flush=True)
    finally:
        if w.engine:
            w.engine.close()


if __name__ == '__main__':
    main()

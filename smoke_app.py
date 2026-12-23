"""Exercise the actual local UI and engine using a hidden test window, no outside services."""
import tkinter as tk, time,json,sys,traceback,os
from pathlib import Path
from desk import Desk,HOME,filedialog,messagebox
root=tk.Tk();root.withdraw()
w=Desk(root)
errors=[]
messagebox.showerror=lambda title,msg:errors.append((title,msg))
def pump(timeout=260):
    end=time.monotonic()+timeout
    while w.job is not None:
        root.update()
        if time.monotonic()>end:raise TimeoutError("Generation did not return")
        time.sleep(.055)
    assert not errors,errors
try:
    w.brief.delete('1.0','end')
    w.brief.insert('1.0','用几句对白写两个人在约会快结束时互相试探。')
    w.runbtn.invoke()
    pump()
    result=w.text()
    assert len(result)>4,result
    from collections import Counter
    counts=Counter(l.strip() for l in result.splitlines() if len(l.strip())>9)
    assert not any(n>3 for n in counts.values()),'Repeated line in UI'
    (HOME/'tmp'/'fresh-ui.txt').write_text(result,encoding='utf8')
    print("Tuned UI response",result[:90],flush=True)
    path=HOME/'tmp'/'ui-test.txt'
    filedialog.asksaveasfilename=lambda **kw:str(path)
    assert w.save() and path.read_text(encoding='utf8')==result
    filedialog.askopenfilename=lambda **kw:str(path)
    w.openbtn.invoke()
    assert result==w.text()
    w.brief.insert('1.0','接着写两人走进一家通宵营业的电影院。')
    w.mode.set(False)
    w.runbtn.invoke()
    end=time.monotonic()+120
    while w.job is not None and len(w.text())<len(result)+10 and time.monotonic()<end:
        root.update()
        time.sleep(.05)
    w.stopbtn.invoke()
    pump()
    assert len(w.text())>len(result) and w.text().startswith(result)
    print("Continue and stop",w.status.cget("text"),flush=True)
    assert w.save()
    p=w.engine.p
    w.close()
    assert p.poll() is not None
    print('Saved, opened, continued, stopped and exited OK',flush=True)
finally:
    if w.engine:w.engine.close()


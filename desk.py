"""Private, offline writing desk. UTF-8 drafts. No cloud or third-party Python dependencies."""
import tkinter as tk
from tkinter import filedialog,messagebox
import os,sys,queue,threading,traceback,time
from pathlib import Path
from engine import Engine,HOME
BG='#F6F4EE';INK='#262F35';ACC='#245848';MUTED='#58706C'
SAMPLE="写一段三百字左右的现代爱情小说。故事从一家即将打烊的便利店开始。只写正文。"
class Desk:
    def __init__(self,root):
        self.root=root
        self.q=queue.Queue()
        self.job=None; self.engine=None; self.closing=False; self.cancel=threading.Event()
        self.saved=''
        root.title("Baihe   /   Gemma 4   /   基础版  0.2")
        root.configure(bg=BG)
        root.geometry('%dx%d'%(min(root.winfo_screenwidth()-85,980),min(root.winfo_screenheight()-100,790)))
        root.minsize(665,505)
        root.protocol('WM_DELETE_WINDOW',self.close)
        def strip(**extra):
            w=tk.Frame(root,bg=BG);w.pack(fill='x',padx=26,**extra);return w
        def lbl(parent,text,**kw):
            x=tk.Label(parent,text=text,bg=BG,fg=kw.pop('fg',MUTED),font=kw.pop('font',('Segoe UI',10)),**kw)
            x.pack(side='left');return x
        def btn(parent,text,command,highlight=False,side='right'):
            x=tk.Button(parent,text=text,command=command,fg='white' if highlight else INK,
              bg=ACC if highlight else '#E8E9E2',activebackground='#CFDCD3',activeforeground=INK,
              borderwidth=0,relief='flat',font=('Segoe UI',10,'bold'),padx=13,pady=6,cursor='hand2')
            x.pack(side=side,padx=(6,0));return x
        h=strip(pady=(14,6))
        lbl(h,'Baihe',fg=INK,font=('Georgia',21,'bold'))
        lbl(h,'   /   Gemma 4 E2B     ·     Offline',font=('Segoe UI',10))
        btn(h,'Save as…',self.save)
        self.openbtn=btn(h,'Open draft',self.openfile)
        def editor(height,expand):
            outer=tk.Frame(root,bg='white',highlightbackground='#D4DCD5',highlightthickness=1)
            outer.pack(fill='both',expand=expand,padx=26,pady=5)
            x=tk.Text(outer,undo=True,autoseparators=True,maxundo=200,wrap='char',height=height,
                font=('Microsoft YaHei UI',11),bg='#FFFEFA',fg=INK,insertbackground=ACC,
                padx=15,pady=10,bd=0,spacing1=2,spacing3=3,selectbackground='#C2DFD4',selectforeground=INK)
            bar=tk.Scrollbar(outer,command=x.yview,relief='flat',bd=0);bar.pack(side='right',fill='y')
            x.configure(yscrollcommand=bar.set);x.pack(fill='both',expand=True)
            return x
        h=strip(pady=(4,0));lbl(h,'Scene brief   /   characters, point of view, next event')
        self.brief=editor(3,False)
        self.brief.insert('1.0',SAMPLE)
        h=strip(pady=(6,0));lbl(h,'Manuscript')
        self.mode=tk.BooleanVar(value=True)
        tk.Checkbutton(h,text='Use Baihe LoRA',font=('Segoe UI',10),bg=BG,fg=ACC,activebackground=BG,
                       variable=self.mode).pack(side='right')
        self.body=editor(7,True)
        bar=strip(pady=(6,15))
        self.status=lbl(bar,'Ready   ·   Ctrl + Enter to write')
        self.runbtn=btn(bar,'Write / Continue',self.begin,True)
        self.stopbtn=btn(bar,'Stop',self.stop)
        self.stopbtn['state']='disabled'
        root.bind('<Control-Return>',lambda e:self.begin())
        root.bind('<Control-s>',lambda e:self.save())
        root.after(80,self.poll)
    def text(self):return self.body.get('1.0','end-1c')
    def save(self):
        p=filedialog.asksaveasfilename(defaultextension='.txt',filetypes=[('UTF-8 text','*.txt'),('Markdown','*.md')])
        if not p:return False
        try:
            s=self.text();Path(p).write_text(s,encoding='utf8');self.saved=s
            self.status['text']='Saved  ·  '+Path(p).name[:32];return True
        except OSError as e:messagebox.showerror('Save error',str(e));return False
    def safe(self):
        if self.saved==self.text():return True
        a=messagebox.askyesnocancel('Baihe','Save your changes before leaving this draft?')
        return self.save() if a else a is not None
    def openfile(self):
        if not self.safe():return
        p=filedialog.askopenfilename(filetypes=[('Text files','*.txt *.md')])
        if not p:return
        try:s=Path(p).read_text(encoding='utf-8-sig')
        except (OSError,UnicodeError) as exc:messagebox.showerror('Use a UTF-8 text file',str(exc));return
        self.body.delete('1.0','end');self.body.insert('1.0',s);self.body.edit_reset();self.saved=s
        self.brief.delete('1.0','end');self.body.see('end')
    def begin(self):
        if self.job is not None:return
        prompt=self.brief.get('1.0','end-1c').strip()
        old=self.text().rstrip()
        if not prompt and not old:return
        if len(prompt)>800:
            messagebox.showinfo('Scene brief','Keep the brief within 800 characters. Put previous scenes in the manuscript.');return
        if old:prompt='续写下面的小说，不重复旧文，沿用人称、称呼和已经发生的事实。接下来的要求：'+(prompt or '自然推进剧情。')+'\n前文末段：\n'+old[-1250:]
        self.cancel.clear()
        self.status['text']='Loading model…' if self.engine is None else 'Writing…'
        self.runbtn['state']=self.openbtn['state']='disabled';self.stopbtn['state']='normal'
        self.body.edit_separator();self.body['state']='disabled'
        self.first=bool(old);self.started=time.monotonic()
        self.job=threading.Thread(target=self.worker,args=(prompt,1. if self.mode.get() else 0.,bool(old)),daemon=True);self.job.start()
    def worker(self,prompt,scale,continuing):
        try:
            if self.engine is None:self.engine=Engine()
            if self.closing:self.engine.close();return
            if not self.cancel.is_set():
                self.q.put(('status','Writing…'))
                gen=self.engine.stream(prompt,scale=scale,continuing=continuing)
                try:
                    for s in gen:
                        if self.cancel.is_set():break
                        self.q.put(('piece',s))
                finally:gen.close()
            msg='Stopped' if self.cancel.is_set() else ('Length limit  ·  Continue to write more' if self.engine.finish=='length' else 'Ready   ·   Update the brief for the next scene')
            self.q.put(('done',msg))
        except Exception as e:
            if self.engine:self.engine.close();self.engine=None
            self.q.put(('error',str(e)))
    def poll(self):
        while not self.q.empty():
            key,v=self.q.get()
            if key=='piece':
                self.body['state']='normal'
                self.body.insert('end',('\n\n' if self.first else '')+v);self.first=False
                self.body.see('end');self.body['state']='disabled'
            elif key=='status':self.status['text']=v
            else:
                self.job=None;self.body['state']=self.runbtn['state']=self.openbtn['state']='normal'
                self.stopbtn['state']='disabled';self.body.edit_separator()
                self.status['text']=v if key=='done' else 'Could not write'
                if key=='error':messagebox.showerror('Baihe',v)
        self.root.after(75,self.poll)
    def stop(self):
        self.cancel.set();self.status['text']='Stopping…'
    def close(self):
        if self.job is not None:
            self.stop();self.root.after(150,self.close);return
        if not self.safe():return
        self.closing=True
        if self.engine:self.engine.close()
        self.root.destroy()
if __name__=='__main__':
    root=tk.Tk()
    app=Desk(root)
    try:root.mainloop()
    finally:
        if app.engine:app.engine.close()


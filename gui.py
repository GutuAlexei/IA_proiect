import tkinter as tk
from tkinter import ttk, messagebox
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json
from main import run
from problems import Traffic, Charging

root = tk.Tk(); root.title('Smart City - Evolutie diferentiala'); root.geometry('820x680')
frame = ttk.Frame(root,padding=15); frame.pack(fill='both',expand=True)
problem = tk.StringVar(value='Semafoare'); scenario = tk.StringVar(value='normal')
for label,var,values in [('Problema',problem,['Semafoare','Statii electrice']),('Scenariu',scenario,['normal','varf'])]:
    row=ttk.Frame(frame); row.pack(fill='x'); ttk.Label(row,text=label,width=20).pack(side='left'); ttk.Combobox(row,textvariable=var,values=values,state='readonly').pack(side='left')
params={}
for label,value in [('Populatie','24'),('Generatii','45'),('F','0.8'),('CR','0.9'),('Seed','42')]:
    row=ttk.Frame(frame); row.pack(fill='x'); ttk.Label(row,text=label,width=20).pack(side='left'); entry=ttk.Entry(row); entry.insert(0,value); entry.pack(side='left'); params[label]=entry
status=tk.StringVar(value='Pregatit'); ttk.Label(frame,textvariable=status).pack(anchor='w')
output=tk.Text(frame,height=9,wrap='word'); output.pack(fill='x')
image_label=ttk.Label(frame); image_label.pack(fill='both',expand=True)
executor=ThreadPoolExecutor(max_workers=1)
def finish(future):
    if not future.done(): root.after(100,lambda:finish(future)); return
    button.config(state='normal')
    try:
        data=future.result(); status.set('Optimizare terminata'); output.delete('1.0','end')
        output.insert('end',f"Fitness initial: {data['before']['fitness']:.3f}\nFitness optimizat: {data['after']['fitness']:.3f}\nSolutie: {data['solution']}\nGrafice si date in results/")
        tag=('traffic' if data['problem']=='Semafoare' else 'charging')+f"_{data['scenario']}_{data['seed']}"
        img=tk.PhotoImage(file=str(Path('results')/f'{tag}_comparison.png')).subsample(2,2); image_label.configure(image=img); image_label.image=img
    except Exception as e: status.set('Eroare'); messagebox.showerror('Eroare',str(e))
def start():
    try:
        p=(Traffic if problem.get()=='Semafoare' else Charging)(scenario.get()); args=[int(params['Populatie'].get()),int(params['Generatii'].get()),float(params['F'].get()),float(params['CR'].get()),int(params['Seed'].get())]
        if not 4<=args[0]<=200 or not 1<=args[1]<=500: raise ValueError('Populatie 4–200; generatii 1–500')
        button.config(state='disabled'); status.set('Optimizare in curs...'); future=executor.submit(run,p,*args); root.after(100,lambda:finish(future))
    except ValueError as e: messagebox.showerror('Parametri',str(e))
button=ttk.Button(frame,text='Ruleaza optimizarea',command=start); button.pack(anchor='w',pady=8)
root.mainloop()

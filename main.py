import argparse, json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from de import optimize
from problems import Traffic, Charging

def run(problem, population=24, generations=45, F=.8, CR=.9, seed=42, out='results'):
    out = Path(out); out.mkdir(parents=True,exist_ok=True)
    x, score, history = optimize(problem.evaluate,problem.bounds,population,generations,F,CR,seed)
    before = problem.evaluate(problem.baseline,True); after = problem.evaluate(x,True)
    tag = f'{type(problem).__name__.lower()}_{problem.scenario}_{seed}'
    result = dict(problem=problem.name,scenario=problem.scenario,seed=seed,population=population,generations=generations,F=F,CR=CR,solution=x.tolist(),before=before,after=after,history=history)
    (out/f'{tag}.json').write_text(json.dumps(result,indent=2))
    fig,ax=plt.subplots(figsize=(7,3.2)); ax.plot(history,label='Cel mai bun individ'); ax.axhline(before['fitness'],ls='--',label='Referinta'); ax.set(xlabel='Generatie',ylabel='Fitness (minimizare)'); ax.legend(); fig.tight_layout(); fig.savefig(out/f'{tag}_convergence.png',dpi=140); plt.close(fig)
    fig,axes=plt.subplots(1,2,figsize=(8,3.6))
    if isinstance(problem,Traffic):
        for ax, data, title in zip(axes,[before,after],['Initial','Optimizat']):
            ax.plot(np.arange(len(data['trace']))*5/60,data['trace']); ax.set(title=title,xlabel='Minute',ylabel='Vehicule in cozi'); ax.set_ylim(0,max(max(before['trace']),max(after['trace']))*1.05+1)
    else:
        for ax, v, data, title in zip(axes,[problem.baseline,x],[before,after],['Initial','Optimizat']):
            ax.scatter(*problem.points.T,c=data['nearest'],s=problem.demand*5,cmap='viridis',vmin=0,vmax=2); ax.scatter(*v.reshape(3,2).T,marker='*',s=170,c='red',edgecolors='black'); ax.set(xlim=(0,10),ylim=(0,10),title=title,xlabel='km',ylabel='km'); ax.set_aspect('equal')
    fig.tight_layout(); fig.savefig(out/f'{tag}_comparison.png',dpi=140); plt.close(fig)
    print(f'{tag}: {before["fitness"]:.3f} -> {score:.3f}; solutie {np.round(x,2)}',flush=True)
    return result

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--problem',choices=['traffic','charging','both'],default='both'); p.add_argument('--scenario',choices=['normal','varf'],default='normal'); p.add_argument('--population',type=int,default=24); p.add_argument('--generations',type=int,default=45); p.add_argument('--F',type=float,default=.8); p.add_argument('--CR',type=float,default=.9); p.add_argument('--seed',type=int,default=42); p.add_argument('--out',default='results'); a=p.parse_args()
    for key, cls in [('traffic',Traffic),('charging',Charging)]:
        if a.problem in (key,'both'): run(cls(a.scenario),a.population,a.generations,a.F,a.CR,a.seed,a.out)

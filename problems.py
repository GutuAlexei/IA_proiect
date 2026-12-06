import numpy as np

class Traffic:
    name = 'Semafoare'
    bounds = [(15,65)]*4 + [(0,90)]*4
    baseline = np.array([42.]*4+[0.]*4)
    def __init__(self, scenario='normal', seed=123):
        self.scenario = scenario
        rng = np.random.default_rng(seed)
        self.dt = 5.
        self.steps = 360
        t = np.arange(self.steps)
        wave = 1 + .25*np.sin(t*2*np.pi/120)
        factor = 1.25 if scenario == 'varf' else 1.
        self.arrivals = rng.poisson(wave[:,None,None]*np.array([[2.5,1.1],[.5,1.8],[.4,1.3],[.3,1.6]])[None,:,:]*factor)
    def evaluate(self, x, details=False):
        green, offset = np.asarray(x)[:4], np.asarray(x)[4:]
        q = np.zeros((4,2)); pending = np.zeros((2,4)); delay = 0.; peak = 0.; exited = 0.; trace=[]
        # Capacitatile se precalculeaza; transferul intre intersectii dureaza 10 secunde.
        phase = (np.arange(self.steps)[:,None]*self.dt-offset)%90
        capacities = np.stack((phase<green,(phase>=green+5)&(phase<85)),axis=2)*4.
        for k, arrivals in enumerate(self.arrivals):
            q += arrivals
            q[:,0] += pending[k%2]; pending[k%2] = 0
            served = np.minimum(q,capacities[k]); q -= served
            pending[k%2,1:] = served[:-1,0]*.8
            exited += served[-1,0]+.2*served[:-1,0].sum()+served[:,1].sum()
            delay += q.sum()*self.dt
            peak = max(peak,q.max())
            if details: trace.append(float(q.sum()))
        total = self.arrivals.sum()
        residual = q.sum()+pending.sum()
        fitness = delay/total + .2*peak + 600*residual/total
        return {'fitness':float(fitness),'delay':float(delay/total),'peak':float(peak),'residual':float(residual),'exited':float(exited),'arrivals':int(total),'trace':trace} if details else float(fitness)


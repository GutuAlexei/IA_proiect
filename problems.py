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

class Charging:
    name = 'Statii electrice'
    bounds = [(0,10)]*6
    baseline = np.array([2.,2.,5.,5.,8.,8.])
    def __init__(self, scenario='normal', seed=123):
        rng = np.random.default_rng(seed)
        centers = np.array([[2,7],[7,2],[8,8],[4,4]])
        self.points = np.clip(np.repeat(centers,12,axis=0)+rng.normal(0,.85,(48,2)),0,10)
        self.demand = rng.integers(2,10,48)*(1.2 if scenario=='varf' else 1.)
        self.capacity = 110.
        self.scenario = scenario
    def evaluate(self,x,details=False):
        stations = np.asarray(x).reshape(3,2)
        dist = np.abs(self.points[:,None,:]-stations[None,:,:]).sum(axis=2)
        nearest = dist.argmin(axis=1); d = dist.min(axis=1)
        loads = np.bincount(nearest,weights=self.demand,minlength=3)
        overload = np.maximum(loads-self.capacity,0).sum()
        uncovered = self.demand[d>3.5].sum()
        cost = (15+20*np.exp(-((stations-5)**2).sum(axis=1)/8)).sum()
        separation = np.linalg.norm(stations[:,None]-stations[None,:],axis=2)
        crowd = np.maximum(1-separation[np.triu_indices(3,1)],0).sum()
        travel = np.dot(d,self.demand)/self.demand.sum()
        fitness = travel + 20*overload/self.demand.sum()+4*uncovered/self.demand.sum()+cost/100+3*crowd
        return {'fitness':float(fitness),'travel':float(travel),'overload':float(overload),'uncovered':float(uncovered),'cost':float(cost),'loads':loads.tolist(),'nearest':nearest.tolist()} if details else float(fitness)

import numpy as np

def optimize(fitness, bounds, population=24, generations=45, F=0.8, CR=0.9, seed=42):
    """DE/rand/1/bin; minimizare; actualizare pe generatii."""
    bounds = np.asarray(bounds, dtype=float)
    if population < 4 or generations < 1 or not 0 < F <= 2 or not 0 <= CR <= 1:
        raise ValueError('Parametri DE invalizi')
    if bounds.ndim != 2 or bounds.shape[1] != 2 or not np.all(bounds[:,0] < bounds[:,1]):
        raise ValueError('Limite invalide')
    rng = np.random.default_rng(seed)
    lo, hi = bounds.T
    x = rng.uniform(lo, hi, (population, len(lo)))
    scores = np.array([fitness(v) for v in x])
    history = [float(scores.min())]
    for _ in range(generations):
        new, ns = x.copy(), scores.copy()
        for i in range(population):
            a,b,c = rng.choice(np.delete(np.arange(population), i), 3, replace=False)
            mutant = np.clip(x[a] + F*(x[b]-x[c]), lo, hi)
            mask = rng.random(len(lo)) < CR
            mask[rng.integers(len(lo))] = True
            trial = np.where(mask, mutant, x[i])
            score = fitness(trial)
            if score <= scores[i]:
                new[i], ns[i] = trial, score
        x, scores = new, ns
        history.append(float(scores.min()))
    i = scores.argmin()
    return x[i], float(scores[i]), history

import argparse
import numpy as np
from de import optimize
from problems import Traffic, Charging

def run(problem, population=24, generations=45, F=.8, CR=.9, seed=42):
    x, score, history = optimize(problem.evaluate, problem.bounds, population, generations, F, CR, seed)
    print(f'{problem.name}: {problem.evaluate(problem.baseline):.3f} -> {score:.3f}; solutie {np.round(x, 2)}')
    return x, score, history

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--problem', choices=['traffic', 'charging', 'both'], default="both")
    p.add_argument('--scenario', choices=['normal', 'varf'], default='normal')
    p.add_argument('--population', type=int, default=24)
    p.add_argument('--generations', type=int, default=45)
    p.add_argument('--F', type=float, default=.8)
    p.add_argument('--CR', type=float, default=.9)
    p.add_argument('--seed', type=int, default=42)
    a = p.parse_args()
    for key, cls in [('traffic', Traffic), ('charging', Charging)]:
        if a.problem in (key, 'both'):
            run(cls(a.scenario), a.population, a.generations, a.F, a.CR, a.seed)

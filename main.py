import numpy as np
from de import optimize

if __name__ == '__main__':
    # Test tehnic al algoritmului, nu o problema propusa pentru proiect.
    x, fitness, history = optimize(lambda x: np.dot(x, x), [(-5, 5)] * 3, 20, 60, seed=1)
    print('Solutie:', x)
    print('Fitness:', fitness)

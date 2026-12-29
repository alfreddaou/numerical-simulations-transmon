import numpy as np
from scipy.special import mathieu_a, mathieu_b

def solve_mathieu(r, ng):
    q = -r/2
    if ng == 0:
        E0 = mathieu_a(0, q)
        E1 = mathieu_b(2, q)
        E2 = mathieu_a(2, q)
    elif ng == 0.5:
        E0 = mathieu_a(1, q)
        E1 = mathieu_b(1, q)
        E2 = mathieu_a(3, q)
    return np.array([E0, E1, E2])

for r in [1, 5, 10, 20, 50, 100]:
    for ng in [0, 0.5]:
        print(r, ng, solve_mathieu(r, ng))
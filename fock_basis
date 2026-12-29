import numpy as np

def build_H_fock(r, N):
    H = np.zeros((N, N))
    for k in range(N):
        for j in range(N):
            if k == j:
                H[k, j] = np.sqrt(8*r)*(j + 1/2) - r - (6*j**2 + 6*j + 3)/12
            elif k == j + 2:
                H[k, j] = -(4*j + 6)*np.sqrt((j+1)*(j+2))/12
            elif k == j - 2:
                H[k, j] = -(4*j - 2)*np.sqrt(j*(j-1))/12
            elif k == j + 4:
                H[k, j] = -np.sqrt((j+1)*(j+2)*(j+3)*(j+4))/12
            elif k == j - 4:
                H[k, j] = -np.sqrt(j*(j-1)*(j-2)*(j-3))/12
    return H

print(np.round(build_H_fock(50, 5), 3))

def solve_fock(r, N):
    H = build_H_fock(r, N)
    E, C = np.linalg.eigh(H)
    return E, C

for r in [1, 5, 10, 20, 50, 100]:
    print("r =", r)
    for N in range(4, 31, 2):
        print(N, solve_fock(r, N)[0][:3])
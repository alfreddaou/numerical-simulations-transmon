import numpy as np

def build_H_phase(r,ng,M):
    h=2*np.pi/M
    t=4/h**2
    H=np.zeros((M,M),dtype=complex)
    for k in range(M):
        for l in range(M):
            if k==l:
                phi=-np.pi+k*h
                H[k,l]=2*t-r*np.cos(phi)
            elif abs(k-l)==1:
                H[k,l]=-t
    H[M-1,0]=-t*np.exp(-2j*np.pi*ng)
    H[0,M-1]=-t*np.exp(-2j*np.pi*ng)
    return H

def solve_phase(r, ng, M):
    H = build_H_phase(r, ng, M)
    E, G = np.linalg.eigh(H)
    return E, G

E, G = solve_phase(50, 0, 200)
print(E[:3])           
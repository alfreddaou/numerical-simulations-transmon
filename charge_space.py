import numpy as np

def build_H(r,ng,ncut):
    size=2*ncut+1
    H=np.zeros((size,size))
    for n in range(-ncut,ncut+1):
       for m in range(-ncut,ncut+1):
        if n==m:
         H[n+ncut,m+ncut]=4*(n-ng)**2
        elif abs(n-m)==1:
         H[n+ncut,m+ncut]=-r/2
    return H

def solve_charge(r,ng,ncut):
   H=build_H(r,ng,ncut)
   E,C=np.linalg.eigh(H)
   return E,C


def find_ncut(r,ng,tol):
  ncut=1
  E_old=solve_charge(r,ng,ncut)[0][:3]
  while True:
    ncut=ncut+1
    E_new=solve_charge(r,ng,ncut)[0][:3]
    delta=np.abs(E_new-E_old)
    if delta.max()<tol:
      return ncut
    E_old=E_new
      
print("r    ng=0  ng=0.25  ng=0.5")
for r in [1, 5, 10, 20, 50, 100]:
  a = find_ncut(r, 0, 1e-10)
  b = find_ncut(r, 0.25, 1e-10)
  c = find_ncut(r, 0.5, 1e-10)
  print(r, a, b, c)

def probabilities(r,ng,ncut):
  E,C=solve_charge(r,ng,ncut)
  size=2*ncut+1
  P=np.zeros((size,3))
  for j in range(3):
    for n in range(-ncut,ncut+1):
      P[n+ncut,j]=C[n+ncut,j]**2
  return P

ncut=15
P=probabilities(50,0,ncut)
for n in range(-4,5):
  print(n, P[n+ncut,0], P[n+ncut,1], P[n+ncut,2])
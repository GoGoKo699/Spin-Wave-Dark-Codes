"""Build the lowering maps directly. Columns are excitation subsets."""
from itertools import combinations
from math import comb
import numpy as np

def dimension(profiles, k):
    n = profiles.shape[1]
    above = list(combinations(range(n),k))
    below = {s:i for i,s in enumerate(combinations(range(n),k-1))}
    A = np.zeros((len(profiles),len(below),len(above)),complex)
    for j,S in enumerate(above):
        for site in S:
            A[:,below[tuple(x for x in S if x != site)],j]=profiles[:,site]
    return len(above)-np.linalg.matrix_rank(A.reshape(-1,len(above)),tol=1.e-9)

for n in range(4,10):
    F = np.fft.fft(np.eye(n))/np.sqrt(n)
    for d in range(1,n//2+1):
        for k in range(1,n+1):
            predicted = comb(d-k+1,k) if d-k+1 >= k else 0
            assert dimension(F[d:],k)==predicted
# A generic rank-three perturbation in six sites kills the two-body dark state.
F = np.fft.fft(np.eye(6))/np.sqrt(6)
G = F[3:] + 0.01*np.random.default_rng(7).normal(size=(3,6))
assert dimension(G,2)==0 and dimension(F[3:],2)==1
# A pair of opposite rotations gives exactly the averaged attenuation.
u,v = F[:3].conj().T,F[3:].conj().T
s=0.2
R = sum((np.sqrt(1-s*s)*v+b*s*u)@(np.sqrt(1-s*s)*v+b*s*u).conj().T for b in (-1,1))/2
np.testing.assert_allclose(R@u,s*s*u,atol=1.e-13)
print("Dark counts verified at 4–9 sites. Perturbation and averaged rates verified at 6 sites.")

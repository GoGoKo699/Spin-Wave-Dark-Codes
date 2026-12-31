"""Exact modular check of the three-photon, ten-site separation equations."""
from itertools import combinations
from math import prod


def check():
    n, k, p = 10, 3, 101
    z = pow(2, (p-1)//n, p)
    assert len({pow(z, i, p) for i in range(n)}) == n

    def target(sites, sign):
        x = [pow(z, sign*i, p) for i in sites]
        return prod((a-b)**2 for a, b in combinations(x, 2)) % p

    # Unknowns are a site-basis matrix and one scalar eigenvalue.
    # Complexifying Hermiticity adds conjugate equations with transposed matrix.
    pivots = {}
    for sign in (1, -1):
        for sites in combinations(range(n), k):
            row = [0]*(n*n) + [-k*target(sites, sign) % p]
            for i, a in enumerate(sites):
                for b in range(n):
                    col = n*a+b if sign == 1 else n*b+a
                    row[col] = target(sites[:i]+(b,)+sites[i+1:], sign)
            for i, coefficient in enumerate(row):
                if not coefficient:
                    continue
                if i in pivots:
                    row[:] = [(a-coefficient*b) % p for a, b in zip(row, pivots[i])]
                else:
                    pivots[i] = [a*pow(coefficient, -1, p) % p for a in row]
                    break
    assert n*n+1-len(pivots) == 27
    d = 2*k-2
    for split in (range(d+1), range(d, -1, -1)):
        assert sum(bool(v) for v in split) == 4
        for sites in combinations(range(n), k):
            lhs = 0
            for i, a in enumerate(sites):
                for b in range(n):
                    e = sum(w*pow(z, (a-b)*m, p) for m, w in enumerate(split))
                    lhs += e*target(sites[:i]+(b,)+sites[i+1:], 1)
            assert (2*lhs-k*d*n*target(sites, 1)) % p == 0
    print("Nullity 27 modulo 101, both rank-four splits verified on all 120 triples.")


if __name__ == "__main__":
    check()

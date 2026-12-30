# A polynomial zero for each forbidden collision

[Storage model](model.md) · [Reproduction](../verification/README.md)

## Translating the lowering constraints

Represent a $`k`$-excitation amplitude by a symmetric array $`A(i_1,\ldots,i_k)`$. Set entries with repeated indices to zero and use the corresponding subset amplitude on distinct indices. Dividing all entries by $`\sqrt{k!}`$ gives the usual isometric embedding. Lowering contracts one coordinate against a bright mode up to a constant factor. Indeed, after fixing $`k-1`$ distinct survivors, each remaining site supplies one possible lost excitation. For a repeated survivor tuple the whole slice is already zero. By symmetry all bright contractions vanish exactly when the array belongs to $`V^{\otimes k}`$.

There is consequently a unique symmetric polynomial $`f`$ of individual degrees at most $`d-1`$ whose values on the grid of roots of unity give the array. Uniqueness follows from univariate interpolation in each coordinate. Conversely such a polynomial describes a dark spin state precisely when all collision entries vanish. One must impose the hard-core constraint even though the single-excitation band is already dark.

## Why the discrete grid suffices

Set two arguments equal to $`z`$. The degree in this variable is at most $`2(d-1)\lt N`$. At all grid choices of the other arguments the resulting polynomial vanishes on $`N`$ distinct values of $`z`$. It must vanish identically in $`z`$ and then, by the same interpolation, in all the other variables. Thus the difference of these two arguments divides $`f`$. Symmetry makes the first quotient antisymmetric in that pair, so the difference divides it again. Distinct linear factors are relatively prime. Hence

```math
f(z_1,\ldots,z_k)=
 \prod_{a\lt b}(z_a-z_b)^2\ g(z_1,\ldots,z_k),
\qquad
\deg_{z_i}g\le d-2k+1 ,
```

where $`g`$ is symmetric. This is the familiar squared zero of bosonic Laughlin polynomials. The interpolation step explains when a sampled spin constraint enforces that continuous zero. If $`2(d-1)\ge N`$, this argument can fail because polynomial values can alias.

For $`k\ge1`$, a basis for $`g`$ consists of the monomial symmetrizations indexed by weakly ordered lists of $`k`$ integers from zero to $`d-2k+1`$. Their number is $`\binom{d-k+1}{k}`$. These arrays give an explicit encoder after orthonormalization. One may compute every sampled array, take its Gram matrix, orthonormalize, and extend the resulting isometry to a unitary. This finite prescription has no claim of efficient synthesis.

The same binomial coefficient counts ways to choose $`k`$ nonadjacent positions on an open string of length $`d`$. Partitioning these strings by the last bit proves the Fibonacci sum. Since there are at most $`d+1`$ sectors, the best single sector carries $`d\log_2((1+\sqrt5)/2)-O(\log d)`$ qubits. The normalized number of physical spins stored can thus stay positive even when at least half of all one-body modes radiate.

## Equal ranks can give different memories

For an arbitrary dark $`d`$-plane choose a full-column-rank basis matrix $`W`$ of size $`N\times d`$. Two-excitation arrays are $`W C W^T`$ with $`C`$ complex symmetric. Their diagonal vanishes precisely when the $`N`$ row evaluations $`w_i^T C w_i`$ vanish. If $`N\ge d(d+1)/2`$ these evaluations generically have full rank. To see this, take rows equal to each coordinate vector and each sum of two different coordinate vectors. They determine every entry. A maximal minor is thus a nonzero polynomial, and the conclusion survives a change of basis, including orthonormalization. A generic plane can be chosen arbitrarily close to the Fourier plane. No sector with more than two excitations can survive if the two-excitation space is zero, by fixing all but two indices of a nonzero array. In the other direction $`N\lt d(d+1)/2`$ always leaves a nonzero two-excitation solution by dimension.

At widths $`N\ge d(d+1)/2`$ the generic total count is therefore $`1+d`$, compared with $`F_{d+2}`$ for the band. This particular contrast concerns a growing dark band of at most order $`\sqrt N`$. The count for the band itself also applies to extensive $`d`$ in the stated range.

## Stationary misalignment

In the [specified rate model](model.md) put

```math
J_R=\sum_{i,j}R_{ij}s_i^+s_j^-,\qquad
J_I=\sum_i s_i^+s_i^- .
```

The map $`R\mapsto J_R`$ is positive by factorization into jump squares. For a normalized dark input $`\Psi`$, including any reference, the column of lowered vectors belongs to $`V`$ in its site index and has squared norm $`k`$. Every allowed projection obeys $`\|P' P_V\|\le\delta`$. Thus $`\langle J_R\rangle_\Psi\le k\delta^2`$ for every allowed mixture.

The no-emission amplitude operator is $`e^{-tJ_R/2}`$. This follows by separating the generator into its anticommutator and jump parts and expanding in ordered jump times. Each jump lowers total excitation, and the no-emission evolution preserves each sector. Every term containing a jump is therefore orthogonal to the initial joint state. The squared fidelity is exactly $`|\langle e^{-tJ_R/2}\rangle_\Psi|^2`$. Scalar Jensen applied to the spectral distribution gives the claimed lower bound. This distinction matters because the no-emission **probability** can exceed the squared overlap when the unnormalized survivor changes direction.

To attain the bound, pair each dark basis vector $`u_i`$ with a distinct orthogonal bright vector $`v_i`$. There are enough because $`N-d\ge d`$. Replace the paired bright vectors by

```math
\sqrt{1-\delta^2}\,v_i\ \pm\ \delta u_i
```

with a common sign and leave the remaining bright vectors unchanged. Each projection has distance $`\delta`$, by the two-dimensional principal-angle calculation. Their equal mixture has no bright-dark cross terms and acts on $`V`$ as $`\delta^2 I`$. Its rate operator on any nominally dark input is $`\delta^2 J_I`$ because every bright contraction vanishes. The no-emission overlap is now exactly $`e^{-tk\delta^2/2}`$ for every code state.

## Choosing a sector

For a required squared fidelity $`f_0`$ between zero and one, take the largest count over the integers satisfying $`k t\delta^2\le-\log f_0`$. The base-two logarithm rounded down is the exact qubit count among these fixed-sector passive codes. At fixed target fidelity a positive fraction of $`d`$ logical qubits remains possible for $`t\delta^2=O(1/d)`$. Conversely, if $`d t\delta^2\to\infty`$ one must take $`k=o(d)`$ and $`\binom{d-k+1}{k}\le(ed/k)^k`$ gives a vanishing fraction. The vacuum case is interpreted separately.

[Science guide](README.md) · [Learning map](../learning/README.md)

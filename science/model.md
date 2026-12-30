# What the reservoir can see

Place $`N`$ two-level emitters on a ring. Write $`s_i^-`$ for lowering at site $`i`$, and $`z_i=\exp(2\pi\mathrm i\, i/N)`$, where $`\mathrm i`$ denotes the imaginary unit. A unit column $`w`$ specifies the jump $`L_w=\sum_i\overline{w_i}s_i^-`$. Choose a **dark band** $`V`$ of $`d`$ consecutive Fourier modes. We assume $`1\le d\le N/2`$. Shifting the band multiplies each coordinate by a known phase, so take powers $`0,\ldots,d-1`$. The nominal bright projection is $`P=I-P_V`$. All jumps from an orthonormal basis of its range act at rate one.

There is no drive, absorption or exchange Hamiltonian. A known common precession can be removed. The exact dark space is the common kernel of the bright jumps. Storage is passive. We compare the returned physical state directly with the encoded input, allowing an arbitrary reference and no recovery. A statement about excitation sector $`k`$ requires the input to have exactly $`k`$ excited spins.

## Counting and stability

The dimension in sector $`k`$ is $`\binom{d-k+1}{k}`$, interpreted as zero for $`2k\gt d+1`$. The vacuum contributes one. Thus the total dimension is $`F_{d+2}`$, with $`F_0=0,F_1=1`$ and the Fibonacci recurrence. A fixed sector already attains the same leading logarithmic storage rate as the whole space.

For imperfect illumination, keep a **constant** rate matrix $`R`$ in the convex hull of rank-$`N-d`$ projections $`P'`$ with operator distance $`\|P'-P\|\le\delta\le1`$. In the eigenbasis of $`R`$ use the associated orthonormal jumps with rates its eigenvalues. This describes a stationary sum of Markov loss generators. It does not model a projection chosen once and held unknown with a classical ensemble average of the final channels.

For any nonempty code inside the nominal dark $`k`$ sector, the worst squared fidelity through time $`t`$ over these rate matrices and pure inputs with a reference is exactly

```math
\exp(-t k\delta^2).
```

The result concerns specified dark codes. Adding an independent loss channel, resolving jumps for feedback, allowing arbitrary time-dependent generators or changing the output recovery changes the task.

**Example.** At six spins with three dark Fourier modes the dimensions from vacuum through two excitations are 1, 3 and 1. A generic small tilt of this three-plane wipes out the last dimension as an exact kernel. Yet that same two-excitation state still has at least $`e^{-2t\delta^2}`$ fidelity in the stationary model. Exact darkness and a useful finite lifetime are different tests.

[Counting and lifetime proof](result.md) · [Physical comparisons](../references/README.md)

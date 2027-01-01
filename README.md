# Dark codes in a band of spin waves

**If d collective modes cannot radiate, what is the dimension of the many-body dark space?**

On a ring of at least 2d two-level emitters, a contiguous dark band supports exactly the **(d + 2)nd Fibonacci number** of states, including the vacuum. At six sites with three dark modes that gives five states. A generic small change of the mode plane leaves only four.

[Science](science/README.md) · [Model and result](science/model.md) · [Proof](science/result.md) · [Study guide](learning/README.md)

## When changing the illumination destroys the memory

Three allowed illumination settings can drive the one-excitation overlap to zero in finite time of order δ⁻², whereas every constant rate matrix retains a positive overlap at every finite time.

[Read the argument](science/switching-loss.md) · [Check the example](verification/check_switching_loss.py)

Run `python3 verification/check_switching_loss.py` from the repository root.

## [First-photon memory for a dark state](science/first-photon-memory.md)

Full heralding yield requires and suffices with 2k−2 memory levels across the first delay for N ≥ 4k−2. At k = 3 and N = 10 the minimum is four. The [joint analysis](science/first-photon-memory.md) connects this model with [Dicke-Heralding-Limit](https://github.com/GoGoKo699/Dicke-Heralding-Limit).

## How the result works

The spins forbid two excitations on the same site. In a sufficiently narrow Fourier band this discrete rule forces a double polynomial zero at every collision. The remaining symmetric polynomials count the independent states.

For a fixed excitation number k and angular error bounded in projection norm by δ, the worst squared fidelity after time t is exp(−tkδ²). This exact lifetime uses a stationary convex mixture of Markov rates, no drive and no recovery. See the [comparison with earlier work](references/README.md).

## Reproduce the examples

Run `python3 verification/verify.py` with NumPy installed. The check constructs the physical lowering matrices, counts their common null vectors and tests the tilt that attains the lifetime bound. The [verification notes](verification/README.md) give the expected result and scope.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).

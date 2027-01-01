# Scientific route

If d collective modes cannot radiate, what is the dimension of the many-body dark space? Start with the [assumptions and exact guarantee](model.md).

The spins forbid two excitations on the same site. In a sufficiently narrow Fourier band this discrete rule forces a double polynomial zero at every collision. The remaining symmetric polynomials count the independent states.

## When changing the illumination destroys the memory

Three allowed illumination settings can drive the one-excitation overlap to zero in finite time of order δ⁻², whereas every constant rate matrix retains a positive overlap at every finite time.

[Read the argument](switching-loss.md) · [Check the example](../verification/check_switching_loss.py)

## Proof sequence

1. [Translating the lowering constraints](result.md#translating-the-lowering-constraints)
2. [Why the discrete grid suffices](result.md#why-the-discrete-grid-suffices)
3. [Equal ranks can give different memories](result.md#equal-ranks-can-give-different-memories)
4. [Stationary misalignment](result.md#stationary-misalignment)
5. [Choosing a sector](result.md#choosing-a-sector)

For a fixed excitation number k and angular error bounded in projection norm by δ, the worst squared fidelity after time t is exp(−tkδ²). This exact lifetime uses a stationary convex mixture of Markov rates, no drive and no recovery.

[Sources](../references/README.md) · [Numerical checks](../verification/README.md) · [Project overview](../README.md)

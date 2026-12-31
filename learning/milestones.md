# Thirty milestones

[Background and notation](README.md) · [Science](../science/README.md)

Read in order. Each target identifies the step that makes the next question possible. The cited sections give the details.

## Physical and mathematical foundations

| ID | Central question | Understanding target and connection | Builds on | Read |
|---|---|---|---|---|
| M01 | What survives without an emission? | Distinguish an unnormalized no-jump state from its conditional normalized state. | Start | [Source](README.md#start-with-one-source) |
| M02 | What can one jump do? | Apply a lowering operator to a spin and identify the resulting excitation sector. | M01 | [Bridge](README.md#connect-it-to-the-experiment) |
| M03 | How can an emission disappear? | Add two amplitudes with opposite phase and see their destructive interference. | M02 | [Bridge](README.md#connect-it-to-the-experiment) |
| M04 | What does a spatial profile select? | Contract one-excitation amplitudes against a normalized complex vector. | M03 | [Model](../science/model.md) |
| M05 | Which modes are invisible? | Pass from a list of bright modes to their orthogonal complement. | M04 | [Model](../science/model.md) |
| M06 | Why consecutive modes? | Express a shifted Fourier band as consecutive monomials times a site-dependent phase. | M05 | [Model](../science/model.md) |
| M07 | What is the spin occupancy rule? | Exclude two excitations at one site even when they originate in different modes. | M06 | [Bridge](README.md#connect-it-to-the-experiment) |
| M08 | How is the memory tested? | Apply the identity on a reference and compare physical input and output without recovery. | M07 | [Model](../science/model.md) |
| M09 | What does tilted illumination mean? | Relate projection distance to the largest sine of a principal angle. | M08 | [Model](../science/model.md) |
| M10 | What is averaged in the model? | Distinguish summing rate matrices from mixing channels at the end of storage. | M09 | [Model](../science/model.md) |

## The argument and its consequences

| ID | Central question | Understanding target and connection | Builds on | Read |
|---|---|---|---|---|
| M11 | How do spin subsets become arrays? | Use symmetric amplitudes with zero diagonal entries and account for permutation multiplicity. | M02, M07 | [Translating the lowering constraints](../science/result.md#translating-the-lowering-constraints) |
| M12 | Why test one array coordinate? | Fix all surviving sites and write the remaining bright contraction. | M11 | [Translating the lowering constraints](../science/result.md#translating-the-lowering-constraints) |
| M13 | Does one index suffice? | Use symmetry to place every coordinate simultaneously in the dark band. | M12 | [Translating the lowering constraints](../science/result.md#translating-the-lowering-constraints) |
| M14 | How is the array interpolated? | Represent each band-limited coordinate by a polynomial on the ring. | M06, M13 | [Translating the lowering constraints](../science/result.md#translating-the-lowering-constraints) |
| M15 | When do sampled zeros extend? | Count the degree after two variables coincide and compare it with the grid size. | M14 | [Why the discrete grid suffices](../science/result.md#why-the-discrete-grid-suffices) |
| M16 | Why does the zero repeat? | Divide by one linear difference and apply antisymmetry of the quotient. | M15 | [Why the discrete grid suffices](../science/result.md#why-the-discrete-grid-suffices) |
| M17 | How do the pairs interact? | Multiply the distinct collision constraints and calculate their cost in each degree. | M16 | [Why the discrete grid suffices](../science/result.md#why-the-discrete-grid-suffices) |
| M18 | Which free polynomials remain? | Choose symmetric monomial orbits within the reduced degree bound. | M17 | [Why the discrete grid suffices](../science/result.md#why-the-discrete-grid-suffices) |
| M19 | What is the sector dimension? | Count ordered exponent lists and identify the last nonempty excitation sector. | M18 | [Why the discrete grid suffices](../science/result.md#why-the-discrete-grid-suffices) |
| M20 | Where does Fibonacci counting enter? | Reinterpret each list as a string with no consecutive occupied positions. | M19 | [Why the discrete grid suffices](../science/result.md#why-the-discrete-grid-suffices) |
| M21 | Can one sector store almost as much? | Compare its maximum count to the total divided by the number of sectors. | M20 | [Why the discrete grid suffices](../science/result.md#why-the-discrete-grid-suffices) |
| M22 | How could a code be prepared? | Sample the basis arrays and orthogonalize them before extending the encoding isometry. | M21 | [Why the discrete grid suffices](../science/result.md#why-the-discrete-grid-suffices) |
| M23 | Is rank alone enough? | Replace the band by a general plane and express two-spin collisions through row evaluations. | M22 | [Equal ranks can give different memories](../science/result.md#equal-ranks-can-give-different-memories) |
| M24 | When does a generic tilt remove a sector? | Construct the independent quadratic evaluations and propagate the obstruction to higher sectors. | M23 | [Equal ranks can give different memories](../science/result.md#equal-ranks-can-give-different-memories) |
| M25 | What happens at six sites? | Compare physical lowering matrices for the exact band and a perturbed three-plane. | M24 | [Test](../verification/README.md) |
| M26 | How is leakage bounded? | Use the lowered column norm to sum the tilted jump rates without counting modes twice. | M09, M13 | [Stationary misalignment](../science/result.md#stationary-misalignment) |
| M27 | Why does Jensen apply? | Use the spectral distribution of a constant positive rate operator on the joint input. | M26 | [Stationary misalignment](../science/result.md#stationary-misalignment) |
| M28 | Is no-jump probability the fidelity? | Compare the norm of the survivor to its overlap with the original state. | M27 | [Stationary misalignment](../science/result.md#stationary-misalignment) |
| M29 | Which perturbation is worst? | Average opposite rotations in disjoint bright-dark planes and verify equality on the code. | M28 | [Stationary misalignment](../science/result.md#stationary-misalignment) |
| M30 | Which sector should be stored? | Optimize the binomial count under the fidelity constraint and identify the lifetime scale. | M19, M21, M29 | [Choosing a sector](../science/result.md#choosing-a-sector) |

## Applying the final milestone to [first-photon memory for a dark state](../science/first-photon-memory.md)

Use John Watrous, [*The Theory of Quantum Information*, chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) (Cambridge, 2018) for the relation between channels, measurement effects and outcome probabilities. Use the squared Vandermonde polynomial to show why only affine first effects survive on the dark band. Compare your calculation with the [finite check](../verification/check_first_photon_memory.py).

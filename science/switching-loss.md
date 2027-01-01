# When changing the illumination destroys the memory

Allow a piecewise constant choice from the [same convex set of rate matrices](model.md). Keep an unobserved loss bath and no Hamiltonian or recovery. Take at least two dark directions, N ≥ 2d, and any 0 < δ ≤ 1. The first time at which an adversarial schedule can give zero fidelity for a specified pure one-excitation dark state lies between 4/δ² and 6 log(3)/δ². No reference is needed for the attack.

## A speed limit

Let ψ be the initial unit vector and w the unnormalized no-jump trajectory. The [sector argument](result.md) still gives fidelity |⟨ψ,w⟩|². At each instant w′=−Jw/2 with J positive and ⟨ψ,Jψ⟩ ≤ kδ² for a nominal k-excitation dark input, including a reference. Integration and Cauchy–Schwarz in the instantaneous positive forms give

    |1−⟨ψ,w(t)⟩|² ≤ (tkδ²/4) ∫₀ᵗ ⟨w,Jw⟩ ds
                    = (tkδ²/4)(1−‖w(t)‖²).

For k=1 a zero requires t ≥ 4/δ². In contrast the stationary theorem gives a positive lower bound exp(−tδ²) for all finite t.

## Three attenuators in a plane

Choose an orthonormal pair in the dark space starting with ψ. Work with real coordinates in this pair. For any unit u in the plane, choose a bright unit v and replace that bright direction in the nominal projection by √(1−δ²)v ± δu. The two projections have the allowed distance. Their equal rate mixture preserves the dark plane and restricts there to δ² times the projector onto u. Holding this rate for 2 log(3)/δ² multiplies the u component by 1/3 and leaves its perpendicular unchanged.

In the perpendicular and attenuated axes a vector starting at angle 60° ends at 30°, since its tangent is divided by three. Its norm is multiplied by 1/√3. Orient the perpendicular axis 60° ahead of the current direction each time. The direction advances 30° per step. After three steps the survivor is orthogonal to ψ and has squared norm 1/27. Every emitted trajectory is in vacuum. Thus even a nonzero survival probability permits zero fidelity. All settings can be computed in advance from the chosen input. This example concerns a worst-case input and uses mixtures of rates within each stage.

[Run the finite check](../verification/check_switching_loss.py) · [Project home](../README.md)

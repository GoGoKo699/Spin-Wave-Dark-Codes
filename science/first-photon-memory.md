# First-photon memory for a dark state

Full heralding yield requires and suffices with 2k−2 memory levels across the first delay for N ≥ 4k−2. At k = 3 and N = 10 the minimum is four.

## Loading the unique band state

The storage calculation identifies a one-dimensional dark sector when k excitations occupy a band of 2k − 1 consecutive Fourier modes and N ≥ 4k − 2. Indeed the symmetric excitation polynomial must vanish twice on every coincident pair. The squared Vandermonde already spends the entire degree budget in each variable. This identifies the desired state but leaves a preparation problem.

Consider a separate loading stage with independent, equally fast decays from the fully excited array. Collect k photons coherently, turn decay off and apply a fixed final spin flip. No site-dependent corrections follow the optical record. The optical state paired with the desired spin state is its conjugate on the symmetric distinct-site subspace. Only the first delay is charged, with arbitrary classical records and a joint measurement allowed afterwards.

## Check the five-mode band

For three excitations on ten sites the polynomial uses powers 0 through 4 in each argument and has total degree six. Split the first photon with two effects whose diagonal weights on these five conjugate modes are

- 0, 1/4, 1/2, 3/4, 1
- 1, 3/4, 1/2, 1/4, 0.

Resolve the unused modes separately. Each displayed effect requires only four levels after conditioning on its outcome. Symmetrizing the first effect over three slots multiplies every monomial by 6/(3 × 4) = 1/2. The second effect gives the same result. Each branch preserves orthogonality of the target to the unwanted optical inputs, so a conditional projection reaches the full yield 1/120.

For necessity it matters that the optical pulse train never contains a repeated site. A first effect only needs to preserve separation on that support. Fourier coefficients with two indices above the band remove the apparent freedom at collisions. The double zeros then force an affine diagonal on the band for every Hermitian effect. A nonzero positive affine diagonal can vanish at only one endpoint, excluding a three-level memory. No storage-lifetime claim is needed during the loading stage.

## Proof and checks

The [full derivation in Dicke-Heralding-Limit](https://github.com/GoGoKo699/Dicke-Heralding-Limit/blob/224a3152f1de668f054e6595ff151baf8ddb4e74/science/first-photon-memory.md) gives the hypotheses, proof and limits. The [original account](https://github.com/GoGoKo699/Spin-Wave-Dark-Codes/tree/7c2f035a75a1cb5b2934c49769465d7a4d82a411/science) supplies the starting model here.

Run `python3 verification/check_first_photon_memory.py` from the repository root to [check the finite example](../verification/check_first_photon_memory.py). See the [guided application](../learning/milestones.md) and [overview](../README.md).

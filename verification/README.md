# Reproduce the finite checks

From the repository root, use Python 3.10 or newer with NumPy 1.24 or newer. Leave assertions enabled.

```sh
python3 verification/verify.py
```

Expected output

```text
Dark counts verified at 4–9 sites. Perturbation and averaged rates verified at 6 sites.
```

The check constructs the physical lowering matrices, counts their common null vectors and tests the tilt that attains the lifetime bound. These checks address the stated finite cases and numerical tolerances. The [proof](../science/result.md) establishes the full result.

[Source code](verify.py) · [Overview](../README.md)

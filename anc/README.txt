Ancillary certificate scripts for "Local approximation of injective matrix
product state projectors at every support size" (Yi Yu).

Requirements: Python >= 3.9; python-flint (Arb ball arithmetic) for the two
certificate scripts. Example without a global install:
    uv run --with python-flint python paper_certificate.py

paper_certificate.py   Section 5: exact whitened Gram entries for lengths 2..10,
                       256-bit enclosures of B_F = 24379.0409... and
                       c/(4 w_B) = 1.983465...e-4 > 1/5042, and 39 cutoff checks.
theorem3_constants.py  Section 6: enclosures of B_* = 230.734..., c_* = 1.01525e-3,
                       C_0 = 10.9747..., b*w^2 = 5.782e-6.
check_paper.py         Section 7: exact rational checks of the free-path
                       magnetization variance, its Dirichlet form and their
                       Rayleigh quotient (an upper bound on the gap) for
                       n = 3..9 and four values of q; the lower gap bound
                       lambda_n(q) >= g is analytic (column-disc argument) and
                       is not computed here; Section 5: exact comparison
                       24380 exp(-k^2/(5042 n)) < 7.14e-18 at n = 1e6, k = 5e5.
                       Standard library only.

*_output.txt hold the outputs of a run on 2026-11-28.

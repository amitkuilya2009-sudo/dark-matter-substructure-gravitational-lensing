# Dark-matter subhalo lensing: reproducibility baseline

Author: Amit Kuilya (working research project)

## What this package does

This is a transparent numerical audit baseline for comparing a hard-truncated
NFW density profile with a hard-truncated cored isothermal profile, matched to
the same 3-D enclosed mass within the same truncation radius.

It:
1. derives the density normalizations from the analytic enclosed-mass formulae;
2. independently integrates the 3-D mass numerically;
3. computes projected surface density using a line-of-sight integral;
4. cross-checks the projection with an Abel-form integral;
5. exports CSV tables and a tolerance-convergence record.

## Model definitions

For `0 < r <= r_t`:

- NFW: `rho(r) = rho_s / [(r/r_s)(1+r/r_s)^2]`
- Cored isothermal: `rho(r) = rho_0 / [1+(r/r_c)^2]`

Both are set to zero for `r > r_t`. This is a **hard 3-D cutoff**; it is not a
smooth tidal-truncation prescription.

Parameters:
- `M_target = 1.0e9 Msun`
- `r_t = 3.0 kpc`
- `r_s = 0.50 kpc`
- `r_c = 0.25 kpc`

The adopted `Sigma_crit = 2.61e9 Msun/kpc^2` is retained only as a benchmark
from the earlier draft. Before publication it must be recomputed consistently
from the stated cosmology and angular-diameter distances.

## Run

Python 3.10+ recommended.

```bash
python -m pip install -r requirements.txt
python audit_profiles.py
```

The script writes:
- `results/projected_profiles.csv`
- `results/tolerance_convergence.csv`

## Important scientific limitation

This is **not** a completed strong-lensing simulation. It does not calculate
the full host-plus-subhalo 2-D lens equation, Jacobian field, critical curves,
caustics, image roots, or magnification anomalies. Earlier headline values for
those quantities must remain withdrawn until a separately tested end-to-end
solver regenerates them.

Do not describe this baseline as independent external validation. It is an
auditable computational cross-check. External validation requires another
researcher to inspect or independently rerun the work.

## Reproducibility record to complete

When running the script, record:
- Python version
- NumPy and SciPy versions
- operating system
- date/time of run
- exact Git commit hash
- console output
- generated CSV files

## AI-use and authorship

Keep an accurate disclosure of any AI assistance used for drafting, coding,
debugging, or editing. The author must understand, test, and take responsibility
for every equation, implementation choice, and interpretation.

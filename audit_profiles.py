"""
Reproducibility baseline for a mass-matched NFW vs cored isothermal subhalo.

Scope:
- Hard 3-D truncation at r_t.
- Analytic normalization and independent numerical 3-D mass integration.
- Projected surface density Sigma(R) via two equivalent line-of-sight integrals.
- Tolerance-convergence table and CSV exports.

This script does NOT calculate the complete host-plus-subhalo 2-D lens map,
critical curves, caustics, image multiplicities, or magnification anomalies.
Those require a separately audited end-to-end lens solver.
"""
from __future__ import annotations

import csv
import math
from pathlib import Path

import numpy as np
from scipy.integrate import quad

OUT = Path("results")
OUT.mkdir(exist_ok=True)

M_TARGET = 1.0e9  # solar masses
R_T = 3.0         # kpc
R_S = 0.50        # kpc, NFW scale radius
R_C = 0.25        # kpc, cored isothermal core radius
SIGMA_CRIT = 2.61e9  # solar masses / kpc^2; adopted benchmark, not recomputed cosmology


def nfw_shape(r: float) -> float:
    x = r / R_S
    if r == 0.0:
        return math.inf
    return 1.0 / (x * (1.0 + x) ** 2)


def core_shape(r: float) -> float:
    x = r / R_C
    return 1.0 / (1.0 + x * x)


def nfw_mass_factor() -> float:
    c = R_T / R_S
    return 4.0 * math.pi * R_S**3 * (math.log1p(c) - c / (1.0 + c))


def core_mass_factor() -> float:
    x = R_T / R_C
    return 4.0 * math.pi * R_C**3 * (x - math.atan(x))


RHO_S = M_TARGET / nfw_mass_factor()
RHO_0 = M_TARGET / core_mass_factor()


def rho_nfw(r: float) -> float:
    return RHO_S * nfw_shape(r) if 0.0 < r <= R_T else (0.0 if r > R_T else math.inf)


def rho_core(r: float) -> float:
    return RHO_0 * core_shape(r) if 0.0 <= r <= R_T else 0.0


def mass_integrand_nfw(r: float) -> float:
    # r^2 rho_NFW ~ r near zero, so define the limiting value as zero.
    return 4.0 * math.pi * r * r * rho_nfw(r) if r > 0 else 0.0


def mass_integrand_core(r: float) -> float:
    return 4.0 * math.pi * r * r * rho_core(r)


def sigma_los(R: float, rho, epsrel: float = 1e-9) -> float:
    """Sigma(R)=2 integral_0^sqrt(rt^2-R^2) rho(sqrt(R^2+z^2)) dz."""
    if R < 0 or R >= R_T:
        return 0.0
    zmax = math.sqrt(R_T**2 - R**2)
    value, _ = quad(
        lambda z: rho(math.sqrt(R * R + z * z)),
        0.0, zmax, epsabs=1e-7, epsrel=epsrel, limit=500
    )
    return 2.0 * value


def sigma_abel(R: float, rho, epsrel: float = 1e-9) -> float:
    """Equivalent Abel projection, with a substitution that removes the endpoint singularity."""
    if R < 0 or R >= R_T:
        return 0.0
    zmax = math.sqrt(R_T**2 - R**2)
    # r = sqrt(R^2+z^2), so the Abel integral equals the LOS integral.
    # This independently evaluates the r-space form using a sine substitution:
    # r = sqrt(R^2 + zmax^2 sin^2(u)); dr transformation is regularized.
    def transformed(u):
        s = math.sin(u)
        c = math.cos(u)
        z = zmax * s
        r = math.sqrt(R * R + z * z)
        # Abel integrand 2*rho(r)*r/sqrt(r^2-R^2) * dr/du
        # dr/du = zmax^2*s*c/r; factors simplify to 2*rho(r)*zmax*c.
        return 2.0 * rho(r) * zmax * c
    value, _ = quad(transformed, 0.0, math.pi / 2, epsabs=1e-7, epsrel=epsrel, limit=500)
    return value


def main():
    m_nfw, err_nfw = quad(mass_integrand_nfw, 0.0, R_T, epsabs=1e-5, epsrel=1e-11, limit=500)
    m_core, err_core = quad(mass_integrand_core, 0.0, R_T, epsabs=1e-5, epsrel=1e-11, limit=500)

    print("Corrected density normalizations")
    print(f"rho_s = {RHO_S:.10e} Msun/kpc^3")
    print(f"rho_0 = {RHO_0:.10e} Msun/kpc^3")
    print("\nIndependent 3-D mass integration")
    print(f"NFW:  {m_nfw:.10e} Msun; relative error = {abs(m_nfw/M_TARGET-1):.3e}")
    print(f"Core: {m_core:.10e} Msun; relative error = {abs(m_core/M_TARGET-1):.3e}")

    radii = [0.05, 0.10, 0.25, 0.50, 1.00, 2.50]
    rows = []
    for R in radii:
        sn = sigma_los(R, rho_nfw)
        sc = sigma_los(R, rho_core)
        sn2 = sigma_abel(R, rho_nfw)
        sc2 = sigma_abel(R, rho_core)
        rows.append({
            "R_kpc": R,
            "Sigma_NFW_Msun_kpc2": sn,
            "Sigma_core_Msun_kpc2": sc,
            "kappa_NFW": sn / SIGMA_CRIT,
            "kappa_core": sc / SIGMA_CRIT,
            "NFW_LOS_vs_Abel_rel_diff": abs(sn-sn2)/max(abs(sn), 1e-300),
            "core_LOS_vs_Abel_rel_diff": abs(sc-sc2)/max(abs(sc), 1e-300),
        })

    with (OUT / "projected_profiles.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    # Tolerance convergence for projected density. scipy quad's epsabs is fixed;
    # epsrel is varied explicitly and the resulting values are archived.
    conv_rows = []
    for eps in [1e-6, 1e-8, 1e-10]:
        for model, rho in [("NFW", rho_nfw), ("cored_isothermal", rho_core)]:
            val = sigma_los(0.10, rho, epsrel=eps)
            conv_rows.append({"model": model, "R_kpc": 0.10, "epsrel": eps, "Sigma": val})
    with (OUT / "tolerance_convergence.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(conv_rows[0].keys()))
        writer.writeheader()
        writer.writerows(conv_rows)

    print("\nProjected profiles (Sigma in Msun/kpc^2)")
    for row in rows:
        print(f"R={row['R_kpc']:.2f} kpc | "
              f"NFW Sigma={row['Sigma_NFW_Msun_kpc2']:.6e}, "
              f"core Sigma={row['Sigma_core_Msun_kpc2']:.6e}, "
              f"LOS/Abel diffs=({row['NFW_LOS_vs_Abel_rel_diff']:.2e}, "
              f"{row['core_LOS_vs_Abel_rel_diff']:.2e})")

    print(f"\nSaved: {OUT/'projected_profiles.csv'}")
    print(f"Saved: {OUT/'tolerance_convergence.csv'}")


if __name__ == "__main__":
    main()

# dark-matter-substructure-gravitational-lensing
 Computational investigations of dark matter substructure, NTIS and NFW density profiles, and perturbations in strong gravitational lensing.


# Dark Matter Substructure and Strong Gravitational Lensing

**Computational Investigations of Dark Matter Subhalos, Density Profiles, and Gravitational Lensing Perturbations**

This repository contains two independent computational research projects investigating the influence of dark matter substructures on strong gravitational lensing.

The primary objective is to explore how different dark matter density profiles and subhalo properties influence gravitational lensing observables through numerical modelling and computational analysis.

## Research Projects

### Paper 1: Quantifying Dark Matter Substructure through Strong Gravitational Lensing

**A Computational Investigation of Image-Position and Magnification Perturbations**

This project investigates how dark matter subhalos perturb the image positions and magnifications of gravitationally lensed background sources.

The computational framework considers a Singular Isothermal Sphere (SIS) host lens and a truncated isothermal subhalo model.

**Main research areas:**
- Strong gravitational lensing.
- Dark matter subhalo perturbations.
- Image-position deviations.
- Magnification perturbations.
- Numerical lens modelling.

Folder: `paper-01-sis-tis-subhalo/`

### Paper 2: The Influence of Dark Matter Subhalo Density Profiles on Strong Gravitational Lensing

**A Comparative Numerical Study of NTIS and NFW Models**

This project investigates the influence of different dark matter density profiles on gravitational lensing properties.

It compares the Non-Singular Truncated Isothermal Sphere (NTIS) and Navarro–Frenk–White (NFW) density profiles using a computational framework.

**Main research areas:**
- Dark matter density profiles.
- NFW and NTIS models.
- Subhalo mass normalization.
- Projected density distributions.
- Gravitational lensing observables.

Folder: `paper-02-ntis-nfw-comparison/`

## Repository Structure

```text
dark-matter-substructure-gravitational-lensing/
│
├── README.md
│
├── paper-01-sis-tis-subhalo/
│   ├── README.md
│   ├── manuscript/
│   ├── src/
│   ├── results/
│   ├── figures/
│   └── environment/
│
└── paper-02-ntis-nfw-comparison/
    ├── README.md
    ├── manuscript/
    ├── src/
    ├── results/
    ├── figures/
    └── environment/
```

## Computational Tools

The projects use or are intended to use:

- Python
- NumPy
- SciPy
- Matplotlib
- Numerical integration
- Computational gravitational lens modelling

## Reproducibility

Source codes, computational methods, and numerical outputs are organized separately for each project.

The repository is being developed to support reproducibility and transparent numerical verification. Some calculations and manuscript results remain under validation; users should consult the individual project documentation for their verification status.

## Researcher

**Amit Kuilya**

Student Researcher | Physics & Astrophysics Enthusiast

ORCID: [0009-0006-5157-5949](https://orcid.org/0009-0006-5157-5949)

GitHub: [amitkuilya2009-sudo](https://github.com/amitkuilya2009-sudo)

## Research Scope

These projects are part of an ongoing exploration of computational astrophysics, gravitational lensing, and the structure of dark matter halos.

The long-term research interest is to understand how gravitational lensing can provide indirect information about the distribution and properties of dark matter in the Universe.

---

**Status:** Research drafts and computational validation in progress.



# Paper 1: Quantifying Dark Matter Substructure through Strong Gravitational Lensing

**A Computational Investigation of Image-Position and Magnification Perturbations**

## Overview

This project explores the gravitational lensing perturbations produced by dark matter substructures in the presence of a Singular Isothermal Sphere (SIS) host lens.

The investigation focuses on numerical modelling of image-position deviations and magnification changes caused by a truncated isothermal subhalo.

## Research Objectives

- Investigate the influence of dark matter subhalos on strong gravitational lensing.
- Study image-position perturbations.
- Examine magnification changes.
- Implement numerical lens-equation calculations.
- Investigate numerical stability and model sensitivity.

## Contents

- `manuscript/` — Research manuscript draft.
- `src/` — Computational source code.
- `results/` — Numerical outputs, when verified.
- `figures/` — Research figures.
- `environment/` — Python dependencies.
- `STATUS_AND_REPRODUCIBILITY.md` — Validation status and reproducibility notes.

## Computational Framework

The project uses Python-based numerical modelling, including gravitational lens equations and Jacobian calculations.

## Validation Status

The main model has undergone an initial numerical check. The reported Jacobian comparison showed a maximum absolute difference of approximately \(4.825\times10^{-10}\) between analytical and finite-difference calculations in the tested configuration.

This check does not independently validate every reported result or manuscript table. Further testing is required.

## Status

Research draft — numerical validation ongoing.



# Paper 2: The Influence of Dark Matter Subhalo Density Profiles on Strong Gravitational Lensing

**A Comparative Numerical Study of NTIS and NFW Models**

## Overview

This project investigates the influence of dark matter density profiles on the gravitational lensing properties of substructures.

Two density models are considered:

1. Non-Singular Truncated Isothermal Sphere (NTIS).
2. Navarro–Frenk–White (NFW).

The models are examined within a common host-lens framework.

## Research Objectives

- Compare NTIS and NFW density distributions.
- Normalize both models to a common total subhalo mass.
- Investigate projected density distributions.
- Explore their potential effects on gravitational lensing observables.
- Develop a reproducible numerical framework.

## Model Parameters

The current model setup considers:

- Subhalo mass: \(10^9 M_\odot\)
- Truncation radius: 3 kpc
- NFW scale radius: 0.50 kpc
- NTIS core radius: 0.25 kpc

## Contents

- `manuscript/` — Research manuscript draft.
- `src/` — Numerical implementation.
- `results/` — Numerical data and outputs.
- `figures/` — Research figures.
- `environment/` — Python dependencies.
- `NUMERICAL_AUDIT.md` — Numerical assumptions and verification status.

## Validation Status

The analytical mass-normalization expressions have been checked. The density normalizations are:

- NFW: approximately \(5.84716\times10^8 M_\odot/\mathrm{kpc}^3\).
- NTIS: approximately \(4.84474\times10^8 M_\odot/\mathrm{kpc}^3\).

The complete projected lensing calculations and previously reported numerical anomalies require further independent recomputation.

## Status

Research draft — numerical validation ongoing.


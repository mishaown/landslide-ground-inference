# ⛰️ Landslide parameter inference

Code for our paper, **Constraint-preserving parameter inference for slow-moving landslides from ground observations**.

We examine what rainfall, pore-water pressure and ground displacement reveal about landslide friction, basal pressure and creep mobility. Our approach fits the combinations controlling movement and reconstructs physical parameters within the original bounds, preserving model predictions under the stated assumptions.

## 🚧 Code and data release

> **We will release the main code and processed study data after the paper is accepted.**

We will add installation and reproduction instructions with the release. Original data sources and software requirements are listed below.

## 🔬 Our study

- **Models:** Bingham, yielded power-law and softplus-smoothed creep.
- **Field sites:** Minor Creek, Johnson Creek and Two Towers.
- **Checks:** synthetic equivalence, parameter constraints and the influence of pressure references and fitting penalties.

## 📊 Original data

- **Minor Creek:** [Lal and Buscarnera's simulator](https://github.com/divyanshulal/Differentiable-Geomechanics-Simulator-for-Landslide-Prediction) and [associated paper](https://doi.org/10.1016/j.compgeo.2026.108323). We use its figure-digitized benchmark observations.
- **Johnson Creek:** [USGS Open-File Report 2007-1127](https://doi.org/10.3133/ofr20071127), Appendix A.
- **Two Towers:** [USGS monitoring data](https://doi.org/10.5066/F7GF0SFS).

## 🛠️ Requirements and licence

Python 3.12 or 3.13; CPU execution. Dependencies are listed in [requirements.txt](requirements.txt).

We distribute our code under the [MIT licence](LICENSE) and retain the upstream simulator's [original licence](vendor/LICENSE). Data remain subject to their original attribution and reuse terms.

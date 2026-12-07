# Minor Creek

The local copy and peer ZIP include `forcing_pressure.csv` (101 rows),
`displacement.csv` (28 surveys) and the attributed `source_simulator.py`. CSVs
export the exact benchmark arrays and nearest-model-step indices. The loader
retains the source tensor precision. All these inputs are excluded from GitHub.

Download [`safe_copy_correction_minor_creek.py`](https://raw.githubusercontent.com/divyanshulal/Differentiable-Geomechanics-Simulator-for-Landslide-Prediction/af99e5e808a3b67d7fe91ad93ee63e58bec52ba9/safe_copy_correction_minor_creek.py)
and save it here as `source_simulator.py`. The pinned source revision is
`af99e5e808a3b67d7fe91ad93ee63e58bec52ba9`. Its licence is retained in `vendor/LICENSE`;
`vendor/provenance.json` records the expected edition for verification.

The embedded arrays contain 101 rainfall/pressure values and 28 displacement
surveys. Units are metres of rainfall per recording interval, kPa pressure,
metres displacement and days. Do not reinterpret the interval rainfall as a
daily measurement. The pressure channel is treated as transient in the benchmark.

The data route is Lal and Buscarnera (2026),
[10.1016/j.compgeo.2026.108323](https://doi.org/10.1016/j.compgeo.2026.108323),
through Li et al. (2023),
[10.1007/s10346-023-02039-1](https://doi.org/10.1007/s10346-023-02039-1),
to Figure 10 of Iverson (2005),
[10.1029/2004JF000268](https://doi.org/10.1029/2004JF000268).
That figure credits the original observations to Iverson and Major (1987).
The source arrays are reused as distributed, without new digitization.

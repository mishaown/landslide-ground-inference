# Landslide parameter inference from ground observations

Companion code for **Constraint-preserving parameter inference for slow-moving
landslides from ground observations**.

The implementation compares original physical parameters with equivalent,
constraint-preserving combinations for Bingham, yielded power-law and
softplus-smoothed creep. It includes synthetic coordinate checks and site-specific
experiments for Minor Creek, Johnson Creek and Two Towers. Scientific derivations,
interpretation and reported results are in the manuscript.

## Repository and local package

The repository is private during author review. The `scripts/` implementation is
present in the local peer-testing package and excluded from Git until acceptance.
A Git clone currently provides the launcher, dependencies, licences and input
instructions; it is not the complete executable implementation. Extract the peer
package to run the experiments. The ZIP includes the ignored code and observational input CSVs, with original
source attribution. It contains no fitted values, model results, figures, logs or
Git history. Data remain excluded from GitHub.

After acceptance, remove `/scripts/` from `.gitignore`, review the source and add
`scripts/` to Git. Keep data and generated outputs excluded. No release occurs
automatically.

## Requirements

Python 3.12 or 3.13 with the packages in `requirements.txt`. CPU execution is
sufficient. `requirements-raw.txt` adds the optional `xlrd` workbook reader;
Windows Excel with `pywin32` is an alternative for the original Johnson Creek
XLS file. No command installs packages or downloads data automatically.

In an existing environment:

```text
python -m pip install -r requirements.txt
python -m pip install -r requirements-raw.txt
```

Use a separate environment when testing on another computer. The supplied code
does not need Blender or a GPU.

## Original inputs

See [data/README.md](data/README.md) for original sources, file names, units and
sensor references. The local copy and peer ZIP include the observational CSVs
and the attributed Minor Creek source needed by its loader. GitHub contains
source instructions only. The code licence does not replace original data/source-code terms.

```text
data/
  sources.json
  minor_creek/source_simulator.py
  minor_creek/forcing_pressure.csv
  minor_creek/displacement.csv
  johnson_creek/development_daily.csv
  johnson_creek/monitoring_daily.csv
  two_towers/monitoring_data.csv
  two_towers/development_daily.csv
  two_towers/monitoring_daily.csv
```

`--data-root PATH` selects another input directory with this layout. The bundled
CSVs contain observations, not fitted predictions. The synthetic check generates
its own inputs. The original Johnson Creek `Appendix_A.xls` is optional and is
needed only to rebuild its daily CSVs from the workbook.

## Quick numerical check

Run from the extracted peer package, choosing an output folder outside it:

```text
python run.py verify --output-root ../landslide-checks
```

This generates the three-pulse synthetic experiment, checks 171 physical sets
per law, evaluates analytic mechanical Jacobians against complex-step derivatives,
and tests coordinate/domain mappings for both field mechanical settings and a
fitted power-law exponent. It performs no field fitting and needs no monitoring
downloads. Generated check records and plots go to the external output folder.

To include the bundled attributed Minor Creek source in verification:

```text
python run.py verify --with-source --data-root ./data --output-root ../source-checks
```

The source check distinguishes upstream implementation agreement from exact
original/combination mapping. Its tolerance retains the archived softplus kernel
convention; see the manuscript appendix.

## Field experiments

```text
python run.py reproduce --site minor-creek --data-root ./data --output-root ../field-run
python run.py reproduce --site johnson-creek --data-root ./data --output-root ../field-run
python run.py reproduce --site two-towers --data-root ./data --output-root ../field-run
```

Use a new output folder for a new run. Reuse the same output root across different
sites or stages of that run. Existing preparation/freeze records are protected
against accidental replacement. Minor Creek uses all benchmark observations;
Johnson Creek and Two Towers retain their declared development/replay splits.
These are reproductions of already examined records, not new blind validation.

Johnson Creek fitting uses the supplied daily CSVs directly. Optional raw-workbook
preparation writes daily inputs to `OUTPUT/prepared_data/johnson_creek/`. It reconstructs logger times, resolves
duplicates, aggregates daily sensors/rainfall and applies the declared short-gap
rule. After obtaining `data/johnson_creek/Appendix_A.xls` from the original provider,
run preparation alone:

```text
python run.py prepare-data --site johnson-creek --data-root ./data --output-root ../field-run
```

The Minor Creek stages are `verify`, `full-reduced`, `creep-synthetic`, `bounds`,
`penalty`, `residuals`, `export`. Johnson Creek stages are `prepare`, `fit`,
`freeze`, `evaluate`, `sensitivity`. Two Towers stages are `prepare`, `fit`,
`freeze`, `evaluate`, `extension`. Select one using `--stage NAME` after its
prerequisites. `--site all` runs all three sites; omit `--stage` for their complete
primary sequences.

After the primary Johnson Creek development fit, reproduce the separate
development-only exponent sensitivity and additional recovery:

```text
python run.py reproduce --site johnson-creek --stage fitted-exponent --output-root ../field-run
```

This does not change the primary fixed-exponent replay. The Two Towers extension
also reuses the selected primary fits without refitting or changing the displacement
reference. All solver budgets, bounds, seeds and residual weights remain in the
site scripts. Default runs can take substantially longer than the quick check.

After generating the complete Minor Creek and Johnson Creek outputs:

```text
python run.py check-results --data-root ./data --results-root ../field-run --output-root ../arithmetic-checks
python run.py figures --site all --data-root ./data --results-root ../field-run --output-root ../field-run
```

Plotting reads locally generated outputs. Nothing is committed or uploaded by
these commands. `check-results` audits the Minor Creek/Johnson Creek output
arithmetic; Two Towers mapping checks also run in `verify` and its fitting/replay
stages. These checks assess numerical implementation, not independently measured
material properties or posterior uncertainty.

## Attribution

Existing constitutive laws and upstream simulator code retain their scientific
credit and licences. Minor Creek source details are in
[vendor/provenance.json](vendor/provenance.json), with its original
[MIT licence](vendor/LICENSE). This repository's software licence is [MIT](LICENSE).

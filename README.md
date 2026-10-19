# MCAF-Trust

Reliability-aware network propagation project scaffold. The existing repository
is the `mcaf-trust/` root shown in the project guide; no nested checkout is needed.

**Status: structure only.** Scientific modules and tests contain purpose
docstrings, not implementations. Configuration values, data, benchmarks, trained
policies, and scientific results have not been supplied or generated. No gates
have passed, no operating point has been chosen, and the final test is not locked.

## Complete data flow

```text
Processed Perturb-seq data
 |-- perturbation metadata and QC
 |-- baseline control expression
 |-- downstream response signatures
 |-- fixed data splits
BioGRID physical interactions
 -> Ensembl mapping
 -> K562 expression filter
 -> fixed sparse network
Reactome memberships
 -> fixed pathway universe
For each eligible target
 |-- degree baseline
 |-- direct-neighbour baseline
 |-- standard RWR
 |-- degree-only matched null
 |-- published degree-aware method
 |-- full MSNN
 |
 -> predicted pathway rankings
Experimental response
 -> observed pathway ranking
 -> per-target metrics
Development outcomes
 -> oracle opportunity
 -> reliability feature study
 -> candidate trust policy
Validation outcomes
 -> choose one operating point
 -> freeze
Untouched test
 -> RWR / MSNN / abstain decision before answer is opened
 -> primary performance and coverage
 -> replication and final interpretation
```

## Directory rules

- `config/` holds human-readable project decisions, not generated results.
- `data/raw/` holds immutable downloaded sources and provenance. Never edit
  downloaded files in place.
- `data/processed/` holds deterministic outputs derived from raw sources.
- `data/cache/` holds recomputable artifacts; deleting them must not change the
  scientific design.
- `src/` holds reusable production logic.
- `tests/` is reserved for module checks, scientific locks, toy networks,
  integration checks, and regression checks.
- `notebooks/` is for inspection, pilots, and figures. It must call production
  modules instead of hiding alternative implementations.
- `results/` separates generated outputs by evidence stage.
- `reports/` holds human-readable decisions, methods, logs, and interpretation.

Empty TSV files reserve the requested paths without inventing schemas or rows.
The Parquet file is a valid empty table with no columns. Neither represents
processed data. The JSON files in `results/final_test/` and `tests/regression/`
explicitly mark their unexecuted or unrecorded state. Notebooks contain only a
markdown description. `.gitkeep` files preserve otherwise empty directories.
Replace placeholders through the future production workflow once schemas and
scientific decisions are defined; do not treat them as inputs or evidence.

## Development environment

This project uses Python 3.12. Create and activate the local virtual environment with PowerShell:

```powershell
py -3.12 -m venv MCAF
.\MCAF\Scripts\Activate.ps1
```

Install the scaffold package with `python -m pip install -e .`. The
`requirements.txt` file points to this package; `environment.yml` provides a
Python 3.12 Conda alternative. Scientific and test dependencies remain to be
specified with the implementations. The CLI files are reserved and expose no
commands yet.

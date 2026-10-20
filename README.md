# Mutation Cascade Analysis Framework (MCAF) 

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

## Local storage and relocation

The active working checkout is `D:\MutationCascadeAnalysisFramework`. Open this
same folder in VS Code and GitHub Desktop so both applications see the same
saved files. It tracks `main` on
`https://github.com/affanndm/Mutation-Cascade-Analysis-Framwork-.git`.
`D:\Projects\MCAF-Trust` is the earlier relocated copy; its unpublished data
checkpoint was incorporated without rewriting history. Avoid editing both copies
independently. Git observes saved files, not unsaved editor buffers.

The workspace selects `MCAF\Scripts\python.exe` relative to its own folder.
Recreate virtual environments after relocation instead of reusing activation
scripts or launchers containing the previous absolute path. Install this package
with `.\MCAF\Scripts\python.exe -m pip install -e .`.

The current downloaded binary inputs are checkpointed on GitHub through Git LFS;
the four recovered input tables are tracked directly in Git with line-ending
conversion disabled. Their contents are included, not just their inventory.
`data/raw/local_file_inventory.tsv` records relative paths, byte sizes, SHA-256
hashes, and completeness/recovery status. It is a byte-integrity inventory, not
a completed scientific source manifest or validation of dataset suitability.

Install Git LFS before cloning. Run `git lfs install` and `git lfs pull` if the
binary paths contain small LFS pointer files instead of the actual datasets.
Verify all seven current inputs against the inventory after a fresh clone.
Do not treat a pushed pointer alone as proof that its file contents were uploaded.

The additional `K562_essential_raw_singlecell_01.h5ad` download is 10,661,879,995
bytes and remains local: it exceeds GitHub's maximum Git LFS per-file size.
Its inventory row records its checksum and explicit local-only status. A clone
does **not** restore this eighth input. It needs separate data storage or a
documented acquisition workflow; no new download, scientific validation, or
response analysis was performed during the Git connection repair.

Four input tables were recovered verbatim from unsaved VS Code buffers during
relocation. The recovered HGNC table and Ensembl-to-Reactome mapping end with
incomplete rows and must not be treated as complete downloads. The inventory
labels these cases explicitly; the buffers and original empty on-disk files are
both retained in the recovery backup. This recovery is not a scientific data
refresh or a passed feasibility gate.

During the 2026-10-19 connection repair, the four buffers in the active checkout
were checkpointed verbatim. Its HGNC buffer differs from the earlier relocated
buffer (4,035,332 versus 6,618,701 bytes); the earlier version remains in commit
`0d95fdb`. The current buffer is still incomplete, not an updated validated source
release. Recovery copies and the before/after inventory are under
`D:\MigrationBackups\MCAF-Trust\github-reconnect-2026-10-19`.

Before the move, an exact original snapshot and verification records were saved
under `D:\MigrationBackups\MCAF-Trust\2026-10-19-200015`. Keep this recovery copy
until the relocated checkout and app integration have been independently checked.
The source checkout is removed only after copy, environment, and integrity checks.
Those checks passed during relocation, but automatic approval review blocked the
final C: deletion. The original therefore remains pending manual cleanup; use
`D:\MutationCascadeAnalysisFramework` for future editor/agent sessions.
This same-drive recovery copy protects the relocation; it is not protection from
a failure of the D: drive. Keep research-data backups on an independent device or
approved backup service as the project grows.

# Returning to coding: the first inspection and screen audit

AI-generated learning guide, dated 2026-10-20. This is not a student-authored
research plan, preregistration, or competition submission. It explains how to do
the next work; the source manifest, dictionary, interpretation, and scientific
decisions remain yours. Start with the companion `README.md` for verified inputs.

## 1. Open the correct project and interpreter

Open **D:\MutationCascadeAnalysisFramework** in VS Code. Use Terminal > New
Terminal for commands. A terminal runs commands; the editor changes source files;
a notebook runs small cells interactively. They serve different purposes.

The active environment is `MCAF\Scripts\python.exe` in this folder. In VS Code,
use Python: Select Interpreter and choose that executable. For a notebook, use
Select Kernel > Python Environments and choose the same executable. Check
`sys.executable` inside the notebook; the selected terminal environment does not
guarantee the notebook chose the same interpreter.

An environment-local kernel named **Python (MCAF-Trust)** has also been registered
under this environment's `share/jupyter/kernels/` directory. No global kernel
setting or system interpreter was replaced.

Run these commands one at a time in PowerShell:

```powershell
Set-Location D:\MutationCascadeAnalysisFramework
.\MCAF\Scripts\python.exe --version
.\MCAF\Scripts\python.exe -m src --help
.\MCAF\Scripts\python.exe -m pytest -q
```

Using the explicit executable avoids dependence on activation or PowerShell's
activation-script policy. Activation is optional:

```powershell
.\MCAF\Scripts\Activate.ps1
```

Read `src/cli.py`, then `src/__main__.py`, then `tests/test_cli_smoke.py`. These
are the small foundation implementation. `ArgumentParser` describes the command;
`def main(...)` defines a reusable function; the entry point calls it; the tests
run real help/version commands from outside the project folder. Other scientific
modules remain scaffolds. Two passing smoke cases do not validate biology.

To rebuild the environment later, create it at its final path with Python 3.12,
then install `requirements.txt`. `requirements-audit-py312.txt` pins the resolved
Windows/Python 3.12 package versions. It is an environment snapshot, not a
scientific protocol or a guarantee for other operating systems/Python versions.

## 2. Refresh a small amount of Python through useful exercises

Do not restart a months-long course. Work through the following in short focused
sessions and move on once you can explain what the code does without copying.

### Exercise A: paths, values, types, and errors

Use a scratch notebook cell to inspect the real path without opening the matrix:

```python
from pathlib import Path

project_root = Path("D:/MutationCascadeAnalysisFramework")
data_path = project_root / "data/raw/perturbseq/K562_essential_raw_singlecell_01.h5ad"

print(type(data_path))
print(data_path.is_file())
print(data_path.stat().st_size)
```

Explain each name, assignment, function call, attribute, and `/` path operation.
The expected file size is 10,661,879,995 bytes. `Path` represents a path; it is
not the data matrix. Practice writing an `if` check that raises
`FileNotFoundError` for a missing path, instead of continuing with a bad input.

### Exercise B: tables, selection, missing values, and grouping

Use the small real library metadata file before the H5AD:

```python
import pandas as pd

metadata_path = project_root / "data/raw/perturbseq/releases/replogle_2022_v1/metadata/KD6_raw_files.csv"
libraries = pd.read_csv(metadata_path)
print(libraries.shape)
print(libraries.columns.tolist())
print(libraries[["library", "gemgroup"]].head())
print(libraries["gemgroup"].nunique())
```

Explain the distinction between a DataFrame and a single column (Series), why
column names use brackets, and what `head`, `isna`, `value_counts`, `nunique`,
and `groupby` do. For this metadata file, 48 library rows/labels are expected.
That is not 48 target genes or proof of 48 independent biological replicates.

### Exercise C: functions, modules, and testable behavior

Write a small path-checking function yourself and import it from a notebook.
Explain parameters, return values, type hints, docstrings, and raised exceptions.
Then read the smoke test and explain why it launches a separate Python process.
Use the [Python 3.12 tutorial](https://docs.python.org/3.12/tutorial/controlflow.html)
and [Pandas introductory tutorials](https://pandas.pydata.org/docs/getting_started/intro_tutorials/index.html)
for the particular concept you are practicing. Leave graph algorithms and model
training until the input/benchmark stages require them.

## 3. Inspect K562 and build the first dictionary

### Where the work belongs

- `src/benchmark_loader.py`: your small reusable file-opening/metadata helpers.
  Keep the first helper narrow; do not implement the whole future benchmark now.
- `notebooks/01_data_audit.ipynb`: import those helpers and inspect their outputs.
- `reports/data_dictionary.tsv`: you create and explain the dictionary here.
- `reports/feasibility_audit.md`: later record what the observations imply.
- `data/raw/source_manifest.tsv`: you complete provenance before using a source
  in processing. Source receipts are in this audit's `evidence/` directory.

Begin by checking your notebook's working directory and interpreter. A notebook
inside `notebooks/` may have that folder as its working directory, so a relative
`data/raw/...` path can point to the wrong location. During initial learning, an
explicit project root is easier to inspect. Reusable production code should take
the root/path as a parameter rather than embed your drive letter.

### First inspect storage structure without reading the expression matrix

The opening helper should use `h5py.File(path, "r")` as a context manager to
list top-level names, the storage shape/type of `X`, and names inside `layers`.
Reading a dataset's shape does not read all its expression values. Inspect any
large non-X layers before a high-level load: backed mode does not guarantee
every possible slot stays lazy. Do not use `[:]` on the full matrix.

Then use [AnnData's read-only backed interface](https://anndata.readthedocs.io/en/stable/tutorials/notebooks/getting-started.html#partial-reading-of-large-data).
The narrow helper in `src/benchmark_loader.py` should check the path and return
`ad.io.read_h5ad(path, backed="r")`. The caller owns closing it. Your notebook
can import that helper and inspect:

```python
adata = open_for_inspection(data_path)
try:
    print(adata.shape)
    print(adata.obs.columns.tolist())
    print(adata.var.columns.tolist())
    print(adata.obs.dtypes)
    print(adata.obs.head())
    print(adata.var.head())
    print(list(adata.layers.keys()))
    print(list(adata.obsm.keys()))
    print(list(adata.uns.keys()))
finally:
    adata.file.close()
```

`open_for_inspection` is a helper for **you to implement** as the exercise above;
it is not already provided by this repository. First explain `try/finally` and
file ownership. Do not run `to_memory`, `to_df`, or `X.toarray` on the full object.

### What you are trying to establish

Identify the actual observation unit; target/promoter labels; guide/construct
labels; non-targeting and core-control labels; processing/library/gem-group
labels; and gene IDs. Verify whether IDs live in columns or the index. Separate
what a field appears to mean from what the source documentation establishes.

Inspect small, deliberately bounded expression slices to check dtype,
non-negativity, missing/non-finite values, and whether raw values are integral.
Float storage does not itself make values normalized; a raw filename does not
itself prove a usable count matrix. Do not choose a DE model before verifying
the input values and experimental grouping.

Your dictionary should record location, actual field name, example, dtype,
missingness, interpretation, intended use, and source verification. Leave an
unverified meaning marked unverified. Do not rename fields to guessed names such
as `target_gene` or `batch` before discovering the actual schema.

Finish this step when you can explain the file's cells/genes/annotations, point
to the real fields, state their verification status, and describe what remains
unknown about counts, batch structure, and controls. No response model is needed
to reach that checkpoint.

## 4. Plan and conduct the essential-vs-genome-wide audit

### Start from a question list, not a propagation score

Create your own comparison table with columns for essential K562, genome-wide
K562, evidence location, and unresolved limitations. Put unknown where an item
has not been measured; do not copy a publication's total as a measured eligible
target count in your processed benchmark.

Work through these questions in this order:

1. **Identity and design:** which screen, day, processing platform, raw/normalized
   file, and measured gene universe are being compared? The two K562 screens
   differ in design/time; they are not interchangeable collections of genes.
2. **Target support:** how many distinct target genes, promoter conditions,
   constructs, cells per target, and control cells exist? Distinguish a gene from
   a promoter and a dual-guide construct from independent guide replication.
3. **Batch/guide support:** which targets and controls occur together in which
   blocks? Can target-vs-control contrasts be estimated with the available design?
   A gem-group label is not automatic evidence of independent biological replication.
4. **Perturbation quality:** is the target measured, suppressed, and supported
   consistently where independent evidence exists? Record distributions and
   exploratory threshold sensitivities without silently promoting them to final QC.
5. **Response reliability and genericity:** do responses reproduce under a
   defensible split, and do shared stress/growth programs dominate distinctions?
   Do not mistake a common response for accurate source-specific prediction.
6. **Representation:** after transparent mapping, how many candidate targets
   have measured responses, appropriate control expression, a usable network
   position, represented pathways, and enough valid matched reference genes?
   Report the **joint intersection**, not a sum of separate eligibility counts.
7. **Replication and resources:** what can RPE1 actually test, what additional
   files are needed, and can the planned computation fit available RAM/disk/time?

The library CSVs acquired here help with library labels and original file
relationships. They cannot supply all target/cell/QC answers. The source audit
lists official bulk and single-cell URLs for future K562 genome-wide/RPE1 work.
Choose the minimum additional acquisition that answers an identified question;
do not start by downloading 65.8 GB merely because the release exists.

### Where the code and outputs belong

Put reusable input/schema checks in `src/benchmark_loader.py` and mapping in
`src/identifiers.py`. Put checks of mapping ambiguity and required columns in
real tests as those functions are implemented. Keep the notebook as an inspection
and explanation layer calling those modules. Save derived audit summaries under
`results/development/` in a new dated run, then explain the evidence in
`reports/feasibility_audit.md`. Do not write derived tables back into `data/raw/`.

Before inspecting RWR/MSNN performance, decide and record what benchmark-quality
evidence would support the primary screen, what would make you narrow it, and
what would make you stop. Screen choice comes before propagation scores; detailed
target QC, count-aware batch-adjusted response construction, fixed target-level
splits, network, and pathway contracts still need their later freezes.

The experimental response is the answer used for evaluation. Method predictions
use the source and control-defined network context. Later reliability/Trust
features must be available before seeing that target's answer. A count-aware
response model must account for the verified grouping/design; aggregated means
are not independent batch-level count replicates.

You are done with the screen-audit stage when you can justify your primary-screen
choice from measured support, reliability, representation, genericity, and compute
constraints, with limitations and predefined gate logic. You are not done merely
because files download or a notebook opens.

## Specification references

- Execution Manual, physical pages 4-6: foundation gate, M4 deliverables, M5
  acquisition/screen audit, then identifier and response-construction stages.
- Definitive Guide, September amendment physical page 3: batch-aware response
  contract; physical pages 78-79: one provenance row per used raw input.
- Coding Concepts Guide, September supplement physical page 3: learn
  AnnData/Pandas/schema and pseudobulk/batch basics before the benchmark audit.

The supplied PDFs are under `C:/Users/nadee/Downloads/Mutacascade/`. These notes
help you learn the workflow; they do not close M4, establish approval status, or
replace your scientific reasoning and student-owned writing.

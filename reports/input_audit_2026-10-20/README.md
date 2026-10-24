# Input-source audit: 2026-10-20

AI-assisted technical acquisition audit. This document is evidence and learning
support, not the student's research plan, preregistration, competition report, or
scientific conclusions. The student's source manifest and data dictionary are
intentionally left for the student to complete.

## Outcome and limits

The existing K562 essential single-cell file is the correct Figshare v1 **raw**
file. Both K562 files and both BioGRID archives match upstream checksums. Eight
additional metadata/source files were acquired at new, versioned paths;
none of the recovered originals was replaced. The new releases pass the receipt
and structural checks recorded in `evidence/acquisition_validation.json`.

This establishes acquisition integrity, not a usable benchmark. No expression
response, model score, propagation result, screen selection, target eligibility
rule, test split, or Trust policy was produced. The internal H5AD schema and
count scale remain for the student's read-only inspection in step 3.

The formal `data/raw/source_manifest.tsv` remains empty by request. Use the
receipts below to prepare it. An incomplete or missing manifest is still a
processing prerequisite even though the files are now available.

## 1. Existing Perturb-seq files: verified identity

Official source: [Figshare article 20029387, version 1](https://api.figshare.com/v2/articles/20029387/versions/1).
The exact JSON is preserved in `evidence/figshare_article_20029387_v1.json`.
The release describes processed expression files, not original sequencing reads.

- `K562_essential_raw_singlecell_01.h5ad`: file **35773219**, 10,661,879,995 bytes;
  local MD5 **4f1122ce1c7f13299a68df6459a266d3**, equal to Figshare's computed MD5.
  Local SHA-256 **3e5a63a9e892b21029bb55fca4e12517a49aad7af6c14133ca63d12cf68c6cee**.
- `K562_essential_raw_bulk_01.h5ad`: file **35773070**, 79,766,954 bytes;
  local MD5 **8321d5d3ffc99db2a5c71edca4189735**, equal to Figshare's computed MD5.
  Local SHA-256 **80de95e54fcbca0e0537d569b43ec92fde6bd0482801505504baebe3118dcadf**.

Both have HDF5 signatures and match the prior local SHA-256 inventory. The raw
and normalized single-cell releases have the same published size, so size alone
would not have established identity. This audit streamed both hashes over each
entire file. It did not infer identity from filenames.

Completed browser-download evidence establishes the bulk file's retrieval date
as **2026-10-19**, ending at **01:39:51 America/Toronto**. The single-cell file's
original completed-download date remains unresolved: matching browser entries
record attempts with zero received bytes and no completion timestamp. Those
attempts are not relabeled as completed acquisitions. Filesystem modification or
copy dates are not substituted. The targeted evidence and derivation are in
`evidence/targeted_download_provenance.json` and `evidence/original_retrieval_dates.json`.
Replogle's Figshare data licence is CC BY 4.0.

## 2. Existing BioGRID files: verified integrity

Version: **5.0.262**. Official [physical-interaction record](https://downloads.thebiogrid.org/File/BioGRID/Release-Archive/BIOGRID-5.0.262/BIOGRID-MV-Physical-5.0.262.tab3.zip)
and [identifier record](https://downloads.thebiogrid.org/File/BioGRID/Release-Archive/BIOGRID-5.0.262/BIOGRID-IDENTIFIERS-5.0.262.tab.zip).

- Physical ZIP: 35,126,043 bytes; MD5 **cebc78565058f169b4f15d6a924b556d**.
- Identifier ZIP: 271,643,186 bytes; MD5 **288e13468c4a87cb09f590f735d0dbb5**.

Each matches the `md5` value in the official download object's
`x-amz-meta-s3cmd-attrs` header, and the compressed size matches the HTTP header.
Both ZIPs pass all member CRC checks. The multipart ETag is **not** treated as an
MD5. Exact headers and comparisons are saved in
`evidence/biogrid_upstream_verification.json`.

The identifier archive expands to 2,506,409,923 bytes; stream it when possible.
The physical file is multi-validated, not a complete list of every physical
interaction. Its [MV definition](https://wiki.thebiogrid.org/doku.php/biogrid_mv)
uses supporting experiments/publications; it is not a K562-specific filter.
Human filtering, unique identifier mapping, loss reporting, undirected edge
deduplication, and control-expression context filtering remain future work.
The official download site licenses the data under MIT. Completed browser records
establish retrieval on **2026-10-19**, ending at **01:40:27 America/Toronto** for
the physical ZIP and **01:43:31** for the identifier ZIP. Their received-byte
counts match the complete upstream file sizes. Only records for the requested
source filenames were retained; a temporary browser-database snapshot passed its
consistency check and was removed after this targeted lookup. These dates are
independent of the later migration/copy timestamps.

## 3. Complete HGNC release acquired without replacing the old buffer

New path:
`data/raw/identifier_sources/releases/2026-10-06/hgnc_complete_set_2026-10-06.tsv`.

The [HGNC archive documentation](https://www.genenames.org/download/archive/)
links to its public Google Cloud bucket. The exact **2026-10-06** archived TSV was
found under `hgnc/archive/archive/monthly/tsv/`, with generation
**1791293906866750**. The generation-specific URL is retained in
`evidence/hgnc_acquisition.json`; it avoids the moving current download.

- Download: 16,973,125 bytes; upstream GCS MD5 and byte size both match.
- SHA-256: **8bf6f686e640dbc864a346484626953621b0500d900d26cd085a35c2782d725d**.
- Structure: 45,233 data rows plus a header; all rows have 53 fields.
- Licence: [CC0](https://www.genenames.org/about/license/).
- Actual acquisition time is recorded in the receipt; local acquisition date is
  2026-10-20 in America/Toronto, not the source release date 2026-10-06.

The original 4,035,332-byte recovered buffer is unchanged. It has 10,053 complete
53-field rows including its header, then a final row with only four fields.
It is not a complete HGNC release. The larger historical buffer also remains in
Git history and migration backups; no recovered version was silently upgraded.

## 4. Complete Reactome v97 files acquired from an immutable archive

New directory: `data/raw/reactome/releases/v97/`.

Source: [Reactome Download Directory v97, Zenodo 21383214](https://zenodo.org/records/21383214),
DOI **10.5281/zenodo.21383214**. The metadata and acquisition receipts are saved.
The three exact archive members are:

- `97/Ensembl2Reactome_All_Levels.txt`: **504,035,190 bytes**;
  SHA-256 **5af5bdcccc3a58cf8742a5013057cc87dea7ea20eefdc675d82f94b3016e11b3**.
- `97/ReactomePathways.txt`: **1,592,393 bytes**;
  SHA-256 **f6d7a2bf89b5bcfe0250a0bc7f51bff94641447911712b8ff129f5b55e52df3a**.
- `97/ReactomePathwaysRelation.txt`: **634,259 bytes**;
  SHA-256 **fd49a624d80c14eb37ae57a02e141d574d5ede3f60022bb99edbd909448a3f1e**.

Only **56,731,509 archive bytes** were requested, including the ZIP index, out of
the 4,732,163,201-byte archive. Exact HTTP ranges, uncompressed lengths, deflate
completion, member CRCs, and local SHA-256 values were checked. The full archive
was not downloaded, so its archive-wide MD5 is explicitly **not verified**.

Structural checks found 3,767,604 six-field membership rows, including 1,126,408
human rows. The pathway catalogue has 23,603 three-field rows, including 2,883
human pathway entries. The hierarchy has 23,717 two-field rows. These are raw
source counts, not a final represented pathway universe or independent findings.
The membership file has no header; do not accidentally consume its first row as
column names. Both species and the role of each identifier must be checked.

The old membership buffer has only 23,610 complete rows and an incomplete final
row, including only six complete human rows. It cannot support a meaningful human
pathway coverage audit. The recovered hierarchy has the same logical lines as
v97 after newline normalization, but different bytes. The recovered pathway
catalogue differs in 30 distinct rows even after newline normalization. Use the
new verified releases for future work, preserving the old evidence.

Licence nuance: [Reactome's data policy](https://reactome.org/license) states CC0
for database data and derived files, while the Zenodo aggregate record declares
CC BY 4.0. Preserve both notices and the archive/member provenance in the source
notes; do not describe the entire downloaded bundle as unambiguously CC0.

## 5. Screen/library metadata acquired; large new screens deferred

Official [SRA/GEO manifest article 20022944 v1](https://api.figshare.com/v2/articles/20022944/versions/1),
CC BY 4.0. New path:
`data/raw/perturbseq/releases/replogle_2022_v1/metadata/`.

- `KD6_raw_files.csv`: 48 library rows for essential K562.
- `KD8_raw_files.csv`: 273 library rows for genome-scale K562.
- `KD8_ultima_raw_files.csv`: 273 alternative-platform library rows.
- `RD7_raw_files.csv`: 56 library rows for RPE1.

All four match the release's byte sizes and computed MD5 checksums. They contain
actual `library` and `gemgroup` fields and filenames for sequencing/matrix
resources. They are **library manifests**, not per-cell guide assignments or
target-support tables. Gem-group labels are processing blocks, not automatically
independent biological replicates. Do not add the two KD8 lists as if they were
546 independent biological replicates; establish the platform/library mapping.

The [original paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC9380471/) identifies
BioProject **PRJNA831566** and the authors' analysis resources. The linked
[Perturbseq_GI repository](https://github.com/thomasmaxwellnorman/Perturbseq_GI)
is an older 2019 analysis codebase; its notebooks are not a ready-made 2022
benchmark specification. The [guide-calling repository](https://github.com/josephreplogle/guide_calling)
also provides processing examples from an earlier study. Do not copy their
schemas or preprocessing assumptions into this benchmark without verification.

The processed-data article identifies these future acquisitions; none was
downloaded in this audit:

- Genome-wide raw bulk: file **35774443**, 374,587,922 bytes,
  computed MD5 **4570b53c9d62ff6df281e622f0350060**.
- Genome-wide raw single-cell: file **35775507**, 65,830,941,948 bytes,
  depositor-supplied MD5 **887e3e6a8c8df6eadf7a3030a53c9546**.
- RPE1 raw bulk: file **35775581**, 95,350,546 bytes,
  computed MD5 **74765fa87635467a869ea972356ae0e7**.
- RPE1 raw single-cell: file **35775606**, 8,700,873,216 bytes,
  depositor-supplied MD5 **6a2a9d0d2bf4ec147f4d1104043b268c**.

For each ID the official file URL is `https://ndownloader.figshare.com/files/ID`.
The large files have a supplied MD5 but an empty server-computed MD5 field in the
pinned article metadata; that distinction is retained. Raw bulk alone is not a
substitute for batch-stratified cell-level counts when estimating DE uncertainty.

## 6. What the student should enter and decide

Use the new `releases/` paths for complete HGNC/Reactome inputs. Copy exact source
URLs, versions/member names, retrieval timestamps, and SHA-256 values from the
receipts into the student's source manifest. Keep rejected recovered inputs
explicitly labeled recovered/incomplete rather than silently treating them as
validated acquisitions. The single-cell file's original retrieval date remains
unresolved; the three completed original downloads have dated browser evidence.

The initial data dictionary and essential-vs-genome-wide comparison are still
student tasks. No primary screen has been chosen. Availability of small library
manifests is progress toward an audit, not completion of cell/guide support,
experimental reliability, generic-response, network, or pathway feasibility.

The active checkout now has its own Python 3.12.10 environment, pinned inspection
dependencies, help/version CLI, and a local notebook kernel. `pip check` passes;
two installation smoke cases pass, including invocation from outside the checkout.
Imports and a synthetic 2-by-3 H5AD read-only backed round-trip pass. These checks
did not read the K562 expression matrix. Exact versions and validation outcomes
are in `evidence/foundation_verification.json`. The editable installation resolves
to this D: checkout, not the former D: or C: copies.
Software-installation smoke checks do not close any scientific gate.
See `START_HERE.md` for the return-to-coding sequence and exact file locations.

## Reproducibility and evidence

`audit_inputs.py` rechecks existing raw bytes, text structure, ZIP CRCs, and
Figshare identity. It requires a new output directory for each run.
`acquire_verified_sources.py` records versioned acquisitions without overwriting
originals. `validate_acquisitions.py` independently rehashes the new files and
checks their table structures. Acquisition scripts deliberately refuse to
overwrite existing receipts or raw files; they are not general-purpose update
commands. Keep this dated run intact and use a new dated run for future work.

The 10.7 GB essential single-cell file remains local-only. New raw files and this
audit are not claimed backed up remotely until a later explicit publication and
verification. A successful source audit does not establish approval status,
student understanding, scientific feasibility, or novelty.

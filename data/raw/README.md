# Raw source data

Keep downloaded source files immutable. Seven input contents are checkpointed:
three binary downloads through Git LFS and four recovered editor-buffer tables
through ordinary Git. `local_file_inventory.tsv` records exact byte sizes, hashes,
and recovery status; it is not proof of scientific suitability or provenance.
The original HGNC and Ensembl-to-Reactome buffers are incomplete. Other recovered tables
remain unverified. Prior buffer versions remain in Git history and local backups.

Complete sources acquired on 2026-10-20 are separate from those recovered files:

- `identifier_sources/releases/2026-10-06/`: exact HGNC archived TSV.
- `reactome/releases/v97/`: complete membership, pathway, and hierarchy files
  retrieved from the pinned Zenodo v97 archive.
- `perturbseq/releases/replogle_2022_v1/metadata/`: four original library manifests.

The inventory includes all 16 physical inputs. The dated technical audit and
receipts under `reports/input_audit_2026-10-20/` record source identity, verified
checksums, retrieval timestamps, source-table checks, and remaining uncertainty.
Use the complete release paths when preparing the student's source manifest;
do not relabel recovered buffers as validated downloads. Their original retrieval
dates remain undocumented. New files are not claimed remotely restored by this audit.

The additional 10,661,879,995-byte
`perturbseq/K562_essential_raw_singlecell_01.h5ad` remains local and is explicitly
excluded from commits because it exceeds GitHub's Git LFS per-file limit. Its
checksum is inventoried, but a clone does not restore its contents. Separate
storage or a documented source-acquisition workflow is still needed.

Record verified source URLs, releases, retrieval dates, file names, checksums,
and accession or licensing details in `source_manifest.tsv` during authorized
acquisition work. The manifest is still empty; do not invent missing provenance.

- `perturbseq/`: processed Perturb-seq source downloads.
- `biogrid/`: BioGRID physical interaction downloads.
- `reactome/`: Reactome membership downloads.
- `identifier_sources/`: identifier mapping source downloads.

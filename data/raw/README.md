# Raw source data

Keep downloaded source files immutable. Seven input contents are checkpointed:
three binary downloads through Git LFS and four recovered editor-buffer tables
through ordinary Git. `local_file_inventory.tsv` records exact byte sizes, hashes,
and recovery status; it is not proof of scientific suitability or provenance.
The HGNC and Ensembl-to-Reactome buffers are incomplete. Other recovered tables
remain unverified. Prior buffer versions remain in Git history and local backups.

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

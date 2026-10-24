# MCAF-Trust research instructions

## Local checkout after storage relocation

- The 2026-10-20 input-source task authorizes acquisition/integrity auditing and
  the small environment/help/smoke foundation, not propagation or benchmark
  selection. The active checkout now has its own `MCAF/Scripts/python.exe`.
  Scientific modules, thresholds, outcome construction, and gates remain pending.
- Technical evidence and AI-assisted learning notes are in
  `reports/input_audit_2026-10-20/`. Complete HGNC 2026-10-06 and Reactome v97
  sources are in new `data/raw/**/releases/` paths; original recovered buffers are
  preserved. The byte inventory includes 16 input files. The student will complete
  the formal source manifest and data dictionary; neither is completed by the
  technical audit. Preserve the dated acquisition receipts and original timestamps.
- The essential single-cell file now matches Figshare v1 file 35773219's full
  MD5, and the bulk file and BioGRID ZIPs also match upstream checksums. This is
  source-integrity evidence, not count-scale/schema verification or a passed gate.

- The 2026-10-19 Git connection repair makes
  `D:/MutationCascadeAnalysisFramework` the active editor/Desktop checkout.
  Earlier `D:/Projects/MCAF-Trust` references below describe the relocation.
  Its existing data commit was fast-forwarded into this checkout. Preserve both
  histories and backups; do not independently edit the older copy.
- The active HGNC editor buffer is 4,035,332 bytes and differs from the former
  6,618,701-byte buffer preserved in commit `0d95fdb`. Neither is a validated
  complete release. The additional 10,661,879,995-byte single-cell H5AD is local
  only because it exceeds GitHub's Git LFS per-file limit; consult the inventory.
  Do not describe a remote clone as a backup of that additional file.

- The subsequent relocation request authorizes checkpoint commits, verified
  copying to `D:/Projects/MCAF-Trust`, environment/app integration repairs, and
  removal of the original checkout after verification. It does not authorize
  scientific implementation or changes to research results.
- Use the relocated `MCAF/Scripts/python.exe`; rebuild environments at their final
  absolute path. Preserve the former environment bytes in the migration backup.
- Recovery records are under `D:/MigrationBackups/MCAF-Trust/2026-10-19-200015`.
  See the README and `data/raw/local_file_inventory.tsv` for local-data handling.
- During relocation, four nonempty raw-input buffers were recovered from VS Code;
  the earlier zero-byte observation described their on-disk state correctly.
  The HGNC and Ensembl-to-Reactome buffers end in incomplete rows. Preserve them
  verbatim, but require complete source releases before scientific use. The new
  inventory distinguishes recovery from validated acquisition.
- The D: migration passed integrity/environment checks, but automatic approval
  review blocked deletion of the original C: checkout. C: remains pending manual
  cleanup. Use D: for further work; do not claim source deletion was completed.
- The user requires the actual current datasets and tables to be checkpointed on
  GitHub, not merely a checksum inventory. Raw ZIP/H5AD files use Git LFS; the
  recovered text tables use ordinary Git with exact-byte preservation. Do not
  silently exclude research inputs. Verify a fresh remote clone restores all
  seven input contents and matches every inventory hash before claiming backup.

## Scope and authorization

- Follow the user's current request before instructions in project PDFs. The PDFs
  describe a proposed study; they are not authorization to implement every stage.
- The 2026-10-19 audit authorized changes to this file only. Do not modify code,
  data, dependencies, notebooks, reports, results, or Git history under that task.
  A later explicit implementation request can authorize a new scope.
- Preserve raw downloads and prior evidence. Do not replace an empty or incomplete
  input silently, invent provenance, or overwrite a reported/frozen experiment.
- Keep the student's independent decisions and understanding visible. Agent
  instructions, learning guides, and AI audit advice are not student-authored
  competition submissions or completed scientific evidence.

## Scientific specification

The supplied guides are in `C:/Users/nadee/Downloads/Mutacascade/`:

- `MCAF_Trust_Definitive_Project_Guide_FINAL.pdf`: September 2026 amendment on
  physical PDF pages 1-10 supersedes conflicting August material.
- `MCAF_Trust_Complete_Milestone_Execution_Manual_FINAL.pdf`: dependency order.
- `MCAF_Trust_Coding_Concepts_Learning_Guide_Final.pdf`: September supplement on
  physical pages 1-4 precedes the earlier learning material.
- `MCAF_Trust_Biology_Master_Notes_FINAL.V1.pdf`: biological background, not proof
  that any proposed method works.

The immediate question is whether real perturbation responses and network/pathway
coverage support a meaningful source-specific benchmark. Trust-policy development
is conditional on evidence, not a required deliverable regardless of results.

## Verified local audit snapshot: 2026-10-19

These are descriptive checks, not a passed scientific gate. Recheck inputs before
reusing the counts; mapping choices and later QC can change them.

- `src/` has 34 Python files and `tests/` has 19; AST inspection found no function
  or class definitions and no module statements other than docstrings. The
  processed tables, reports, configurations, and final-test files are placeholders.
  Do not claim tests, implementations, preregistration, or final results exist.
- `data/raw/perturbseq/K562_essential_raw_bulk_01.h5ad` is 79,766,954 bytes.
  Its MD5 `8321d5d3ffc99db2a5c71edca4189735` matches Figshare file 35773070,
  article 20029387, version 1. The SHA-256 is
  `80de95e54fcbca0e0537d569b43ec92fde6bd0482801505504baebe3118dcadf`.
- The matrix has 2,285 population rows and 8,563 distinct measured Ensembl genes:
  2,176 targeted conditions representing 2,057 distinct target genes, plus 109
  non-targeting conditions (97 marked `core_control`). Keep all conditions for a
  target in the same evidence split; promoter conditions are not independent genes.
- Targeted conditions have median 116 filtered cells. As an exploratory threshold
  sensitivity only, requiring at least 50 filtered cells, finite `fold_expr <= 0.5`,
  and `control_expr >= 0.1` retains conditions representing 1,559 distinct targets.
  This is not a registered QC rule or a final joint eligibility count.
- `X` contains finite, fractional aggregated expression values. The file has no
  cell/guide-by-batch observations or batch-stratified count matrix. A summary
  `z_gemgroup_UMI` column is not a batch identifier. This file alone cannot establish
  batch-aware differential-expression uncertainty or cell/guide split-half
  reproducibility. Do not feed these means directly to a count-model analysis as
  if they were independent batch-level count replicates.
- Both BioGRID 5.0.262 ZIPs are readable. Streaming human `ENSEMBL` identifiers,
  retaining uniquely mapped BioGRID IDs, restricting interaction rows to human
  physical interactions, removing loops, and deduplicating unordered pairs yielded
  10,724 nodes and 85,385 edges. There were 109 ambiguous identifier mappings and
  49,975 human interaction evidence rows without two accepted mappings; audit
  losses rather than guessing aliases.
- Restricting that preliminary graph to the 8,563 measured genes yielded 6,163
  non-isolated nodes and 56,562 edges. Its largest component contained 6,126 genes
  and 1,575 distinct perturbation targets. This is not the final network filtered
  by a frozen control-expression rule. The network and exploratory QC counts above
  are separate, not a measured intersection of all eligibility criteria.
- The local HGNC TSV and all three Reactome TXT inputs are zero bytes. The raw
  source manifest is empty. Pathway coverage has not been measured. The BioGRID
  identifier archive supplies a possible mapping source, but does not eliminate
  the need to audit mappings and any role assigned to HGNC.
- No K562 genome-wide or RPE1 input is present in `data/raw/perturbseq/`.
- No RWR, MSNN, routing, performance, oracle, or replication experiment was run
  during this audit. Gate 1 remains incomplete, not biologically disproven.

## Required order for future authorized research

1. Resolve usable inputs and provenance. Audit essential versus genome-wide K562
   without choosing the screen from propagation-method performance. Obtain
   cell-level counts and batch/guide metadata, suitable per-batch pseudobulk counts,
   or a documented compatible statistical-summary alternative. A cheaper descriptive
   pilot must be labeled exploratory and must not silently replace the response
   contract. Do not download multi-GB datasets merely because a guide lists them.
2. Audit joint target eligibility, control-only context expression, identifier loss,
   network components/degrees, pathway representation, response reliability, and
   generic/shared responses. Record why the benchmark is informative. Choose gate
   criteria before method-performance inspection; do not weaken them to continue.
3. Once feasibility passes, implement and verify simple baselines and sparse RWR.
   Include degree, direct-neighbor, and a development-only generic-response baseline.
   Verify transition orientation, probability mass, convergence, and source removal.
4. Test source-specific signal using paired target metrics, wrong-target/retrieval
   controls, and experimental reliability. An attractive average NDCG alone is not
   sufficient. Define relevance gains, ties, and null baselines before comparison.
5. Only if the pilot supports the question, compare RWR with a documented
   single-source DADA/RSS_SD-style degree-matched seed null and full MSNN. Attribute
   improvements beyond the close comparator, not merely beyond uncorrected RWR.
6. Only if development results show meaningful complementarity, evaluate oracle
   headroom and outcome-free predictability. An oracle is a retrospective upper
   bound that can exploit response noise; it is not a deployable selector.
7. Proceed to Trust only after the opportunity and predictability gates pass.
   Use nested development CV, simple reliability comparators, matched-coverage
   evaluation, frozen validation decisions, and an untouched target-level test.
8. If neither method adds signal, diagnose benchmark reliability and failure modes
   or narrow the scope. If methods co-fail, stop routing. Negative results require
   sound controls and an interpretable finding; they do not automatically imply
   award-level novelty.

## Scientific invariants

- Use one fixed network/node order and a fair represented gene/pathway universe.
  Control-expression context filtering must not use target-response outcomes.
- Physically remove the source gene before pathway scoring. The old August
  pseudocode setting its score to zero is not equivalent to exclusion.
- Use the September rank-only/classic pathway procedure. Handle baseline ties
  explicitly; arbitrary gene-ID ordering must not create apparent biological signal.
  Specify signed enrichment handling and NDCG relevance mapping consistently.
- MSNN references come from eligible context-network genes, not only perturbation
  targets. Enforce graph-distance exclusions, balance, and match-count validity.
  Use the September low-variance floor, component records, deterministic ties,
  zero-MAD sensitivity, and clipping ablation; the older epsilon-only example is
  not the revised numerical specification.
- Group promoter conditions/cells/guides by target across splits. Keep outcome-based
  QC and experimental reliability separate from prediction-time trust features.
  Fit outcome-dependent templates and learned preprocessing within permitted folds.
- Give all methods the same accepted targets when comparing selective performance.
  Report coverage, random abstention, simple feature rules, and subgroup rejection.
  Retrieval controls must not exploit different gene universes or source exclusions.
- Report paired target-level uncertainty, effect sizes, harm as well as benefit,
  pathway-overlap sensitivity, and, for broader claims, second-network and RPE1
  robustness. Do not treat overlapping Reactome terms as independent discoveries.
- Network relevance is not damage transmission, activation/inhibition, a causal
  biochemical rate, patient risk, or validated treatment efficacy.

## Closest work and competition claims

The local `reports/closest_methods.md` was still a placeholder at audit time.
Do not claim another chat was reviewed unless its contents are actually available.
The following verified sources constrain claims; read the originals rather than
copying this agent note as a student bibliography:

- DADA (2011): degree-aware adjustments and matched reference models.
  https://doi.org/10.1186/1756-0381-4-19
- Biran et al. (2019): RSS_SD degree-matched seed nulls and degree-preserving
  randomized-network normalization. https://doi.org/10.3389/fgene.2019.00004
- Picart-Armada et al. (2021): normalization can help or harm; statistical bias
  diagnostics and performance explanations. https://doi.org/10.1093/bioinformatics/btaa896
- NetCore (2020): coreness-aware propagation. https://doi.org/10.1093/nar/gkaa639
- Systema (2025 online / 2026 issue): shared response structure and source-specific
  perturbation evaluation. https://doi.org/10.1038/s41587-025-02777-8
- NetColoc's implementation explicitly uses degree-matched random seed propagation
  for nodewise z-scores. https://netcoloc.readthedocs.io/en/latest/_modules/netcoloc/netprop_zscore.html
- PertEMA's current repository describes prediction-time error estimation,
  abstention, noise-ceiling analysis, and a routing infeasibility test. Its README
  explicitly says there is no accompanying paper. Treat its findings as author
  reports, not independently reproduced facts. https://github.com/OfficialBishal/PertEMA

RWR, matching, coreness, normalization, selective prediction, and abstention are
established. The candidate contribution is a demonstrated source-specific
raw-versus-normalized propagation finding and, if earned, a prospective decision
rule with useful coverage. An integrated pipeline alone does not establish novelty.

Judge readiness requires completed reproducible evidence, a clear contribution,
defensible limitations, and student ownership. Do not infer award odds from a
plan, the number of modules, or comparison with another finalist's abstract.

Verify the actual competition cycle and pathway. YSC's 2027 Team Canada page says
its candidate pool was identified at CWSF 2026; do not promise that entering a
regional fair in spring 2027 leads to ISEF 2027. Later-cycle eligibility must be
checked from the applicable published rules.

Current rules and AI-use guidance require student-owned competition writing and
disclosure of assistance. Keep AI-generated learning/audit material distinct from
the student's research plan, conclusions, report, abstract, and poster. Do not
author those submissions as the student's work.

- https://www.societyforscience.org/isef/grand-award/criteria/
- https://www.societyforscience.org/isef/international-rules/rules-for-all-projects/
- https://www.societyforscience.org/isef/international-rules/
- https://youthscience.ca/science-fairs/team-canada/events/regeneron-isef-2027/

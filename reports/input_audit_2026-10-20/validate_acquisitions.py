"""Verify the new downloads and report source-table structure, not model results."""

from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

from audit_inputs import audit_bytes, audit_text, write_json


def main() -> None:
    """Check receipts, TSV widths, human representation, and library metadata.

    Human membership rows are a source-availability check. They are not a count
    of usable pathways after identifier mapping, network filtering, or source
    removal. No eligibility or method-performance thresholds are selected here.
    """
    root = Path(__file__).resolve().parents[2]
    evidence = Path(__file__).resolve().parent / "evidence"
    receipts = json.loads((evidence / "new_acquisitions.json").read_text())["files"]
    checked = []
    for receipt in receipts:
        path = root / receipt["local_path"]
        print("Validating", receipt["local_path"], flush=True)
        observed = audit_bytes(path)
        assert observed["sha256"] == receipt["sha256"], str(path)
        assert observed["bytes"] == receipt["bytes"], str(path)
        row = {"local_path": receipt["local_path"], "receipt_hash_verified": True}
        if path.suffix in (".tsv", ".txt"):
            row["structure"] = audit_text(path)
            expected_width = 6 if path.name.startswith("Ensembl2") else 3 if path.name == "ReactomePathways.txt" else 2 if path.name == "ReactomePathwaysRelation.txt" else None
            if expected_width is not None:
                assert set(row["structure"]["field_count_histogram"]) == {expected_width}
            else:
                # The HGNC header and every data row must have the same width.
                assert len(row["structure"]["field_count_histogram"]) == 1
            if expected_width in (3, 6):
                species = Counter()
                with path.open(encoding="utf-8", newline="") as stream:
                    for fields in csv.reader(stream, delimiter="\t"):
                        species[fields[-1]] += 1
                row["species_row_counts"] = dict(species)
                assert species["Homo sapiens"] > 0
        elif path.suffix == ".csv":
            with path.open(encoding="utf-8-sig", newline="") as stream:
                reader = csv.DictReader(stream)
                rows = list(reader)
                fields = reader.fieldnames
            assert rows and "library" in fields and "gemgroup" in fields
            row["library_metadata"] = {
                "fields": fields, "rows": len(rows),
                "distinct_libraries": len({item["library"] for item in rows}),
                "distinct_gemgroup_labels": len({item["gemgroup"] for item in rows}),
                "meaning_limit": "library records; not a cell/target eligibility table or count of biological replicates",
            }
        checked.append(row)
    # Inspect the recovered membership file separately; never fix it in place.
    old_species = Counter()
    old_path = root / "data/raw/reactome/Ensembl2Reactome_All_Levels.txt"
    with old_path.open(encoding="utf-8", newline="") as stream:
        for fields in csv.reader(stream, delimiter="\t"):
            if len(fields) == 6:
                old_species[fields[-1]] += 1
    comparisons = {}
    for name in ("ReactomePathways.txt", "ReactomePathwaysRelation.txt"):
        old_lines = (root / "data/raw/reactome" / name).read_text(encoding="utf-8").splitlines()
        new_lines = (root / "data/raw/reactome/releases/v97" / name).read_text(encoding="utf-8").splitlines()
        # This tests copy/paste line-ending changes separately from actual row
        # differences. A recovered editor buffer is not called byte-identical.
        comparisons[name] = {
            "same_logical_lines_after_newline_normalization": old_lines == new_lines,
            "old_rows": len(old_lines), "new_rows": len(new_lines),
            "old_only_distinct_rows": len(set(old_lines) - set(new_lines)),
            "new_only_distinct_rows": len(set(new_lines) - set(old_lines)),
        }
    result = {"new_files_verified": checked,
              "recovered_membership_complete_row_species": dict(old_species),
              "recovered_tables_vs_v97": comparisons,
              "scientific_benchmark_gate_passed": False}
    write_json(evidence / "acquisition_validation.json", result)
    print(json.dumps(result, indent=2), flush=True)


if __name__ == "__main__":
    main()

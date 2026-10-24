"""Recheck input bytes and source identities without performing biological analysis.

This is an AI-assisted acquisition audit, not a benchmark or a student submission.
It reads the existing raw files without modifying them. A fresh output directory
is required so a later rerun cannot silently overwrite this audit's evidence.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import urllib.request
import zipfile
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


def write_json(path: Path, value: object) -> None:
    """Create a UTF-8 evidence file and refuse to overwrite an earlier result."""
    with path.open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write("\n")


def audit_bytes(path: Path) -> dict:
    """Hash the full file once; MD5 permits comparison with Figshare's checksum.

    SHA-256 pins our local bytes. Matching an upstream MD5 is an additional
    acquisition-integrity check, not a claim of scientific validity. Both hashes
    are updated in one streaming pass to avoid loading a large H5AD into memory.
    """
    before = path.stat()
    sha256 = hashlib.sha256()
    md5 = hashlib.md5(usedforsecurity=False)
    with path.open("rb") as stream:
        signature = stream.read(8)
        stream.seek(0)
        for block in iter(lambda: stream.read(8 * 1024 * 1024), b""):
            sha256.update(block)
            md5.update(block)
    after = path.stat()
    if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
        raise RuntimeError(f"Input changed during audit: {path}")
    result = {
        "bytes": after.st_size,
        "sha256": sha256.hexdigest(),
        "md5": md5.hexdigest(),
        # Copy/migration timestamps are retained as observations, never relabeled
        # as the original retrieval date, which is currently undocumented.
        "observed_mtime_utc": datetime.fromtimestamp(
            after.st_mtime, timezone.utc
        ).isoformat(),
        "original_retrieved_date": None,
    }
    if path.suffix == ".h5ad":
        result["hdf5_signature_matches"] = signature == b"\x89HDF\r\n\x1a\n"
    return result


def audit_zip(path: Path) -> dict:
    """Check every ZIP member's CRC without extracting or rewriting the input."""
    with zipfile.ZipFile(path) as archive:
        bad_member = archive.testzip()
        members = [
            {"name": item.filename, "bytes": item.file_size, "crc32": item.CRC}
            for item in archive.infolist()
        ]
    return {"bad_crc_member": bad_member, "members": members}


def audit_text(path: Path) -> dict:
    """Describe structural completeness, without repairing recovered buffers.

    A uniform field count and trailing newline are useful checks, but neither
    proves a complete release. A valid final row can still precede truncation.
    """
    widths: Counter[int] = Counter()
    last_row: list[str] = []
    first_row: list[str] = []
    with path.open(encoding="utf-8-sig", newline="") as stream:
        for index, row in enumerate(csv.reader(stream, delimiter="\t")):
            if index == 0:
                first_row = row
            widths[len(row)] += 1
            last_row = row
    with path.open("rb") as stream:
        if path.stat().st_size:
            stream.seek(-1, 2)
            ends_in_newline = stream.read(1) in (b"\n", b"\r")
        else:
            ends_in_newline = False
    return {
        "rows_including_possible_header": sum(widths.values()),
        "field_count_histogram": dict(sorted(widths.items())),
        "first_row": first_row,
        "last_row_field_count": len(last_row),
        "last_row_excerpt": "\t".join(last_row)[:240],
        "ends_in_newline": ends_in_newline,
    }


def main() -> None:
    """Save an upstream snapshot and a reproducible local byte-integrity audit."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    root = args.root.resolve(strict=True)
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    started = datetime.now(timezone.utc).isoformat()
    source_url = "https://api.figshare.com/v2/articles/20029387/versions/1"
    request = urllib.request.Request(source_url, headers={"User-Agent": "MCAF-input-audit/1"})
    with urllib.request.urlopen(request, timeout=45) as response:
        upstream_bytes = response.read()
    article = json.loads(upstream_bytes)
    (out / "figshare_article_20029387_v1.json").write_bytes(upstream_bytes)
    upstream_files = {item["name"]: item for item in article["files"]}
    with (root / "data/raw/local_file_inventory.tsv").open(encoding="utf-8") as stream:
        inventory = list(csv.DictReader(stream, delimiter="\t"))
    rows = []
    for item in inventory:
        path = root / item["relative_path"]
        print(f"Hashing {item['relative_path']}", flush=True)
        row = {"relative_path": item["relative_path"], **audit_bytes(path)}
        row["matches_previous_inventory"] = (
            row["bytes"] == int(item["bytes"])
            and row["sha256"] == item["sha256"]
        )
        row["previous_content_status"] = item["content_status"]
        if path.suffix == ".zip":
            row["zip"] = audit_zip(path)
        elif path.suffix in (".txt", ".tsv"):
            row["text"] = audit_text(path)
        if path.name in upstream_files:
            source = upstream_files[path.name]
            expected_md5 = source.get("computed_md5") or None
            row["figshare"] = {
                "article_id": article["id"],
                "version": article["version"],
                "file_id": source["id"],
                "source_url": source["download_url"],
                "expected_bytes": source["size"],
                "expected_md5": expected_md5,
                "size_matches": row["bytes"] == source["size"],
                "md5_matches": row["md5"] == expected_md5 if expected_md5 else None,
            }
        rows.append(row)
        print(f"Checked {path.name}: inventory={row['matches_previous_inventory']}", flush=True)
        # Persist each completed file so a later I/O failure cannot discard the
        # evidence already checked. Each name is unique within this fresh run.
        write_json(out / f"file_{len(rows):02d}.json", row)
    write_json(out / "local_audit.json", {
        "started_utc": started,
        "finished_utc": datetime.now(timezone.utc).isoformat(),
        "root": str(root),
        "figshare_metadata_url": source_url,
        "files": rows,
        "scope": "input integrity and provenance only; no benchmark/model evaluation",
    })
    if not all(row["matches_previous_inventory"] for row in rows):
        raise SystemExit("Inventory mismatch: inspect preserved evidence before processing")


if __name__ == "__main__":
    main()

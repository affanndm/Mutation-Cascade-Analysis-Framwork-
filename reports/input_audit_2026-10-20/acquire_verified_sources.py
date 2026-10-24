"""Acquire complete, pinned source files while preserving recovered originals.

Only four small library manifests, one HGNC release, and three Reactome members
are downloaded. Reactome members are read through verified HTTP byte ranges;
the full 4.7 GB archive and additional single-cell screens are not downloaded.
This acquisition record supplies evidence for the student's future manifest.
"""

from __future__ import annotations

import base64
import binascii
import hashlib
import io
import json
import struct
import urllib.parse
import urllib.request
import zipfile
import zlib
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
EVIDENCE = Path(__file__).resolve().parent / "evidence"


def now() -> str:
    """Record actual acquisition time rather than filesystem copy timestamps."""
    return datetime.now(timezone.utc).isoformat()


def snapshot(name: str, url: str) -> dict:
    """Preserve the exact official metadata response used for this acquisition."""
    with urllib.request.urlopen(url, timeout=45) as response:
        data = response.read()
        headers = dict(response.headers)
    path = EVIDENCE / name
    with path.open("xb") as stream:
        stream.write(data)
    with path.with_suffix(".receipt.json").open("x", encoding="utf-8") as stream:
        json.dump({"source_url": url, "retrieved_utc": now(), "headers": headers}, stream, indent=2)
    return json.loads(data)


def download(path: Path, url: str, expected_size: int, expected_md5: str) -> dict:
    """Stream to a new path and require both upstream size and MD5 to match."""
    if path.exists():
        raise FileExistsError(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    started = now()
    sha256 = hashlib.sha256()
    md5 = hashlib.md5(usedforsecurity=False)
    size = 0
    temporary = path.with_suffix(path.suffix + ".part")
    with urllib.request.urlopen(url, timeout=60) as response, temporary.open("xb") as stream:
        headers = dict(response.headers)
        for block in iter(lambda: response.read(1024 * 1024), b""):
            size += len(block)
            if size > expected_size:
                raise ValueError(f"Response exceeds expected size: {url}")
            sha256.update(block)
            md5.update(block)
            stream.write(block)
    if size != expected_size or md5.hexdigest() != expected_md5:
        raise ValueError(f"Downloaded source mismatch; .part retained for diagnosis: {url}")
    temporary.rename(path)
    return {
        "local_path": path.relative_to(ROOT).as_posix(),
        "source_url": url,
        "retrieved_started_utc": started,
        "retrieved_finished_utc": now(),
        "bytes": size,
        "sha256": sha256.hexdigest(),
        "md5": md5.hexdigest(),
        "upstream_size_and_md5_match": True,
        "response_headers": headers,
    }


class RangeReader(io.RawIOBase):
    """Expose only the archive byte ranges needed by Python's ZIP index reader."""

    def __init__(self, url: str, size: int):
        self.url = url
        self.size = size
        self.position = 0
        self.etag: str | None = None
        self.requested_bytes = 0

    def seekable(self) -> bool:
        return True

    def readable(self) -> bool:
        return True

    def tell(self) -> int:
        return self.position

    def seek(self, offset: int, whence: int = 0) -> int:
        self.position = offset if whence == 0 else self.position + offset if whence == 1 else self.size + offset
        if not 0 <= self.position <= self.size:
            raise ValueError("ZIP seek outside archive")
        return self.position

    def open_range(self, offset: int, length: int):
        """Reject servers that ignore Range before consuming a full archive body."""
        end = offset + length - 1
        request = urllib.request.Request(self.url, headers={
            "Range": f"bytes={offset}-{end}", "Accept-Encoding": "identity",
        })
        response = urllib.request.urlopen(request, timeout=60)
        expected = f"bytes {offset}-{end}/{self.size}"
        if response.status != 206 or response.headers.get("Content-Range") != expected:
            response.close()
            raise ValueError("Source did not honor the precise requested archive range")
        etag = response.headers.get("ETag")
        if self.etag is not None and etag != self.etag:
            response.close()
            raise ValueError("Archive changed between range requests")
        self.etag = etag
        self.requested_bytes += length
        return response

    def read(self, length: int = -1) -> bytes:
        length = self.size - self.position if length < 0 else min(length, self.size - self.position)
        if length <= 0:
            return b""
        # The central directory is small. Refuse accidental whole-archive reads.
        if length > 16 * 1024 * 1024:
            raise ValueError("Unexpectedly large ZIP index read")
        with self.open_range(self.position, length) as response:
            data = response.read(length + 1)
        if len(data) != length:
            raise ValueError("Truncated ZIP range")
        self.position += length
        return data


def extract_member(reader: RangeReader, item: zipfile.ZipInfo, path: Path) -> dict:
    """Retrieve one deflated member, checking uncompressed size and ZIP CRC.

    The ZIP index supplies member offsets, compressed lengths, and expected CRC.
    SHA-256 pins the exact extracted bytes. The archive-wide MD5 is deliberately
    not claimed verified because most archive bytes are never downloaded.
    """
    if path.exists():
        raise FileExistsError(path)
    if item.compress_type != zipfile.ZIP_DEFLATED or item.flag_bits & 1:
        raise ValueError("Expected an unencrypted deflated member")
    reader.seek(item.header_offset)
    header = reader.read(30)
    fields = struct.unpack("<4s5H3I2H", header)
    if fields[0] != b"PK\x03\x04":
        raise ValueError("Invalid member header")
    filename_length, extra_length = fields[-2:]
    member_name = reader.read(filename_length).decode("utf-8")
    if member_name != item.filename:
        raise ValueError("Central-directory/local-header filename mismatch")
    offset = item.header_offset + 30 + filename_length + extra_length
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".part")
    digest = hashlib.sha256()
    md5 = hashlib.md5(usedforsecurity=False)
    crc, size, compressed_read = 0, 0, 0
    inflater = zlib.decompressobj(-15)
    started = now()
    with reader.open_range(offset, item.compress_size) as response, temporary.open("xb") as stream:
        for block in iter(lambda: response.read(1024 * 1024), b""):
            compressed_read += len(block)
            decoded = inflater.decompress(block)
            size += len(decoded)
            if size > item.file_size:
                raise ValueError("Member exceeds ZIP index size")
            crc = binascii.crc32(decoded, crc)
            digest.update(decoded)
            md5.update(decoded)
            stream.write(decoded)
        tail = inflater.flush()
        size += len(tail)
        crc = binascii.crc32(tail, crc)
        digest.update(tail)
        md5.update(tail)
        stream.write(tail)
    if (compressed_read != item.compress_size or size != item.file_size
            or crc != item.CRC or not inflater.eof or inflater.unused_data):
        raise ValueError("Member length/deflate/CRC check failed; .part preserved")
    temporary.rename(path)
    return {
        "local_path": path.relative_to(ROOT).as_posix(),
        "source_url": reader.url,
        "archive_member": item.filename,
        "retrieved_started_utc": started,
        "retrieved_finished_utc": now(),
        "bytes": size, "sha256": digest.hexdigest(), "md5": md5.hexdigest(),
        "compressed_bytes_retrieved": compressed_read,
        "zip_crc32_expected": f"{item.CRC:08x}",
        "zip_crc32_observed": f"{crc:08x}",
        "member_integrity_checks_passed": True,
        "full_archive_md5_verified": False,
        "version": "Reactome v97; Zenodo 21383214",
        "licence_note": "Reactome data policy: CC0; Zenodo aggregate record: CC BY 4.0; retain both notices",
    }


def main() -> None:
    """Retrieve pinned releases and retain acquisition receipts for every file."""
    receipts = []
    # An explicit archived date and GCS generation prevent a moving 'current'
    # download from being mistaken for the student's October 6 release.
    listing_url = "https://storage.googleapis.com/storage/v1/b/public-download-files/o?prefix=hgnc%2Farchive%2Farchive%2Fmonthly%2Ftsv%2F&maxResults=1000"
    listing = snapshot("hgnc_monthly_listing.json", listing_url)
    item = next(x for x in listing["items"] if x["name"].endswith("hgnc_complete_set_2026-10-06.tsv"))
    expected_md5 = base64.b64decode(item["md5Hash"]).hex()
    print("Downloading complete HGNC 2026-10-06", flush=True)
    receipt = download(ROOT / "data/raw/identifier_sources/releases/2026-10-06/hgnc_complete_set_2026-10-06.tsv",
                       item["mediaLink"], int(item["size"]), expected_md5)
    receipt.update(version="2026-10-06", gcs_generation=item["generation"], licence="CC0")
    receipts.append(receipt)
    with (EVIDENCE / "hgnc_acquisition.json").open("x", encoding="utf-8") as stream:
        json.dump(receipt, stream, indent=2)

    article = snapshot("figshare_article_20022944_v1.json", "https://api.figshare.com/v2/articles/20022944/versions/1")
    for item in article["files"]:
        print("Downloading library metadata", item["name"], flush=True)
        receipt = download(ROOT / "data/raw/perturbseq/releases/replogle_2022_v1/metadata" / item["name"],
                           item["download_url"], item["size"], item["computed_md5"])
        receipt.update(version="Figshare article 20022944 v1", file_id=item["id"], licence=article["license"]["name"])
        receipts.append(receipt)

    record = snapshot("reactome_zenodo_21383214.json", "https://zenodo.org/api/records/21383214")
    archive = next(f for f in record["files"] if f["key"] == "reactome-download-directory.zip")
    reader = RangeReader(archive["links"]["self"], archive["size"])
    with zipfile.ZipFile(reader) as source:
        members = {item.filename: item for item in source.infolist()}
        index = []
        for name in ("ReactomePathways.txt", "ReactomePathwaysRelation.txt", "Ensembl2Reactome_All_Levels.txt"):
            item = members["97/" + name]
            index.append({"name": item.filename, "bytes": item.file_size, "compressed_bytes": item.compress_size,
                          "crc32": f"{item.CRC:08x}", "header_offset": item.header_offset})
            print("Retrieving pinned Reactome member", item.filename, flush=True)
            receipt = extract_member(reader, item, ROOT / "data/raw/reactome/releases/v97" / name)
            receipts.append(receipt)
            with (EVIDENCE / (name + ".acquisition.json")).open("x", encoding="utf-8") as stream:
                json.dump(receipt, stream, indent=2)
    result = {"finished_utc": now(), "files": receipts, "reactome_members": index,
              "archive_bytes_requested_total": reader.requested_bytes,
              "full_archive_size": archive["size"], "full_archive_md5_verified": False}
    with (EVIDENCE / "new_acquisitions.json").open("x", encoding="utf-8") as stream:
        json.dump(result, stream, indent=2)
    print("Acquisitions verified; old recovered files and student manifest unchanged.", flush=True)


if __name__ == "__main__":
    main()

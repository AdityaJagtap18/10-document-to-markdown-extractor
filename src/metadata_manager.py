"""JSON sidecar metadata management for converted documents."""

import json
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass
class ConversionMetadata:
    """Metadata recorded for each document conversion attempt."""

    original_filename: str
    original_file_hash: str
    conversion_timestamp: str
    docling_version: str
    page_count: int | None
    processing_duration_sec: float
    output_markdown_filename: str | None
    conversion_status: str
    warnings: list[str]
    error_details: str | None = None
    ocr_enabled: bool = True
    ocr_used: bool = False
    input_size_bytes: int = 0
    output_size_bytes: int = 0


def save_metadata(metadata: ConversionMetadata, metadata_dir: Path, stem: str) -> Path:
    """Write conversion metadata to a UTF-8 JSON sidecar file."""
    metadata_dir.mkdir(parents=True, exist_ok=True)
    meta_path = metadata_dir / f"{stem}.json"
    meta_path.write_text(
        json.dumps(asdict(metadata), indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    return meta_path


def load_all_metadata(metadata_dir: Path) -> list[dict]:
    """Load all JSON sidecar files from the metadata directory."""
    if not metadata_dir.exists():
        return []
    records: list[dict] = []
    for path in sorted(metadata_dir.glob("*.json")):
        try:
            records.append(json.loads(path.read_text(encoding="utf-8")))
        except (json.JSONDecodeError, OSError):
            continue
    return records

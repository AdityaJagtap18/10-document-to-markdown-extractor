"""CSV reporting and safe ZIP archive generation."""

import io
from pathlib import Path
import zipfile

import pandas as pd

from src.document_converter import PdfConversionResult


SUMMARY_COLUMNS = [
    "source_filename",
    "status",
    "page_count",
    "processing_duration_sec",
    "input_size_bytes",
    "output_size_bytes",
    "output_filename",
    "ocr_used",
    "sha256",
    "warnings",
    "error_details",
    "timestamp",
    "docling_version",
]


def results_to_dataframe(results: list[PdfConversionResult]) -> pd.DataFrame:
    """Convert a list of PdfConversionResult objects into a pandas DataFrame."""
    rows = []
    for res in results:
        rows.append(
            {
                "source_filename": res.source_filename,
                "status": res.status,
                "page_count": res.page_count,
                "processing_duration_sec": res.processing_duration_sec,
                "input_size_bytes": res.input_size_bytes,
                "output_size_bytes": res.output_size_bytes,
                "output_filename": res.output_filename or "",
                "ocr_used": res.ocr_used,
                "sha256": res.sha256 or "",
                "warnings": "; ".join(res.warnings) if res.warnings else "",
                "error_details": res.error_details or "",
                "timestamp": res.timestamp,
                "docling_version": res.docling_version,
            }
        )
    if not rows:
        return pd.DataFrame(columns=SUMMARY_COLUMNS)
    return pd.DataFrame(rows, columns=SUMMARY_COLUMNS)


def save_conversion_summary(
    results: list[PdfConversionResult], csv_path: Path
) -> pd.DataFrame:
    """Write conversion summary results to a CSV file."""
    df = results_to_dataframe(results)
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(csv_path, index=False, encoding="utf-8")
    return df


def create_markdown_zip_bytes(markdown_dir: Path) -> bytes:
    """Bundle all Markdown files in markdown_dir into an in-memory ZIP with safe relative paths."""
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, mode="w", compression=zipfile.ZIP_DEFLATED) as zf:
        if markdown_dir.exists():
            for md_file in sorted(markdown_dir.glob("*.md")):
                if md_file.is_file():
                    # Store only the clean basename inside the ZIP
                    zf.write(md_file, arcname=md_file.name)
    buffer.seek(0)
    return buffer.getvalue()

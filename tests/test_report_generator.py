"""Tests for CSV summary reporting and ZIP bundle export."""

from pathlib import Path
import zipfile

import pandas as pd

from src.document_converter import PdfConversionResult
from src.report_generator import create_markdown_zip_bytes, save_conversion_summary


def test_save_conversion_summary_creates_csv(tmp_path: Path) -> None:
    results = [
        PdfConversionResult(
            status="success",
            source_filename="doc1.pdf",
            source_path="/tmp/doc1.pdf",
            output_filename="doc1.md",
            page_count=3,
            processing_duration_sec=1.25,
            input_size_bytes=2048,
            output_size_bytes=512,
        ),
        PdfConversionResult(
            status="failed",
            source_filename="bad.pdf",
            source_path="/tmp/bad.pdf",
            error_details="Corrupted PDF",
        ),
    ]
    csv_path = tmp_path / "conversion_summary.csv"
    save_conversion_summary(results, csv_path)

    assert csv_path.exists()
    df = pd.read_csv(csv_path)
    assert len(df) == 2
    assert list(df["source_filename"]) == ["doc1.pdf", "bad.pdf"]
    assert list(df["status"]) == ["success", "failed"]


def test_create_markdown_zip_bytes_contains_only_md_with_safe_paths(tmp_path: Path) -> None:
    md_dir = tmp_path / "markdown"
    md_dir.mkdir()
    (md_dir / "a.md").write_text("# A\n", encoding="utf-8")
    (md_dir / "b.md").write_text("# B\n", encoding="utf-8")
    (md_dir / "ignore.txt").write_text("skip me", encoding="utf-8")

    zip_bytes = create_markdown_zip_bytes(md_dir)
    zip_file = tmp_path / "bundle.zip"
    zip_file.write_bytes(zip_bytes)

    with zipfile.ZipFile(zip_file, "r") as zf:
        names = sorted(zf.namelist())
        assert names == ["a.md", "b.md"]
        assert zf.read("a.md").decode("utf-8") == "# A\n"

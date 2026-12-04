"""Tests for batch processing, failure isolation, and duplicate handling."""

from pathlib import Path

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

from src.batch_processor import BatchProcessor
from src.config import ConversionConfig
from src.document_converter import DoclingPdfConverter


def _make_pdf(path: Path, text: str) -> None:
    c = canvas.Canvas(str(path), pagesize=letter)
    c.drawString(72, 720, text)
    c.save()


def test_batch_failure_isolation_and_duplicate_skipping(tmp_path: Path) -> None:
    valid_a = tmp_path / "valid_a.pdf"
    valid_b = tmp_path / "valid_b_copy.pdf"
    corrupt = tmp_path / "corrupt.pdf"
    empty = tmp_path / "empty.pdf"
    not_pdf = tmp_path / "readme.txt"

    _make_pdf(valid_a, "Document A content")
    valid_b.write_bytes(valid_a.read_bytes())  # Identical hash -> should be skipped
    corrupt.write_bytes(b"%PDF-1.4\ncorrupted-bytes")
    empty.write_bytes(b"")
    not_pdf.write_text("plain text", encoding="utf-8")

    converter = DoclingPdfConverter(
        config=ConversionConfig(do_ocr=False, table_mode="fast", device="cpu")
    )
    processor = BatchProcessor(converter=converter)

    summary = processor.process_files(
        [valid_a, valid_b, corrupt, empty, not_pdf],
        markdown_dir=tmp_path / "md",
        metadata_dir=tmp_path / "meta",
        assets_dir=tmp_path / "assets",
        overwrite=True,
        allow_duplicates=False,
    )

    assert summary.total_documents == 5
    assert summary.successful_conversions == 1
    assert summary.skipped_duplicates == 1
    assert summary.failed_conversions == 3
    assert summary.total_pages_processed == 1

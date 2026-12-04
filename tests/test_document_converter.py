"""Tests for single PDF conversion using synthetic structured PDFs."""

import json
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from src.config import ConversionConfig
from src.document_converter import DoclingPdfConverter


def _build_structured_pdf(path: Path) -> None:
    doc = SimpleDocTemplate(str(path), pagesize=letter)
    styles = getSampleStyleSheet()
    story = [
        Paragraph("Quarterly Engineering Report", styles["Heading1"]),
        Spacer(1, 12),
        Paragraph("1. System Overview", styles["Heading2"]),
        Paragraph(
            "The extraction pipeline processes PDF documents into structured Markdown "
            "while preserving headings, paragraphs, and tabular data.",
            styles["BodyText"],
        ),
        Spacer(1, 12),
        Paragraph("2. Performance Metrics", styles["Heading2"]),
    ]
    data = [
        ["Component", "Latency (ms)", "Status"],
        ["Parser", "42", "Healthy"],
        ["TableFormer", "185", "Healthy"],
    ]
    table = Table(data)
    table.setStyle(
        TableStyle(
            [
                ("GRID", (0, 0), (-1, -1), 1, colors.black),
                ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ]
        )
    )
    story.append(table)
    doc.build(story)


def test_single_pdf_conversion_extracts_structure_and_metadata(tmp_path: Path) -> None:
    pdf_path = tmp_path / "synthetic_report.pdf"
    _build_structured_pdf(pdf_path)

    md_dir = tmp_path / "md"
    meta_dir = tmp_path / "meta"
    assets_dir = tmp_path / "assets"

    converter = DoclingPdfConverter(
        config=ConversionConfig(do_ocr=False, table_mode="fast", device="cpu")
    )
    result = converter.convert_file(
        pdf_path, markdown_dir=md_dir, metadata_dir=meta_dir, assets_dir=assets_dir
    )

    assert result.status == "success"
    assert result.page_count == 1
    assert result.output_path is not None
    assert Path(result.output_path).exists()
    assert result.metadata_path is not None
    assert Path(result.metadata_path).exists()

    md_text = Path(result.output_path).read_text(encoding="utf-8")
    assert "Quarterly Engineering Report" in md_text
    assert "System Overview" in md_text
    assert "TableFormer" in md_text

    meta = json.loads(Path(result.metadata_path).read_text(encoding="utf-8"))
    assert meta["original_filename"] == "synthetic_report.pdf"
    assert meta["conversion_status"] == "success"
    assert meta["original_file_hash"] == result.sha256


def test_repeated_conversion_without_overwrite_creates_unique_file(tmp_path: Path) -> None:
    pdf_path = tmp_path / "repeat.pdf"
    _build_structured_pdf(pdf_path)

    md_dir = tmp_path / "md"
    meta_dir = tmp_path / "meta"
    assets_dir = tmp_path / "assets"

    converter = DoclingPdfConverter(
        config=ConversionConfig(do_ocr=False, table_mode="fast", device="cpu")
    )
    r1 = converter.convert_file(
        pdf_path, markdown_dir=md_dir, metadata_dir=meta_dir, assets_dir=assets_dir, overwrite=False
    )
    r2 = converter.convert_file(
        pdf_path, markdown_dir=md_dir, metadata_dir=meta_dir, assets_dir=assets_dir, overwrite=False
    )
    assert r1.status == "success"
    assert r2.status == "success"
    assert r1.output_filename == "repeat.md"
    assert r2.output_filename == "repeat_1.md"

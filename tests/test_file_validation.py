"""Tests for PDF file validation and SHA-256 hashing."""

from pathlib import Path

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

from src.document_converter import compute_sha256, validate_pdf_file


def _create_simple_pdf(path: Path, text: str = "Hello PDF") -> None:
    c = canvas.Canvas(str(path), pagesize=letter)
    c.drawString(72, 720, text)
    c.save()


def test_valid_pdf_passes(tmp_path: Path) -> None:
    pdf_path = tmp_path / "valid.pdf"
    _create_simple_pdf(pdf_path)
    is_valid, err, pages = validate_pdf_file(pdf_path)
    assert is_valid is True
    assert err is None
    assert pages == 1


def test_missing_file_fails(tmp_path: Path) -> None:
    is_valid, err, pages = validate_pdf_file(tmp_path / "missing.pdf")
    assert is_valid is False
    assert "not found" in (err or "").lower()
    assert pages is None


def test_invalid_extension_rejected(tmp_path: Path) -> None:
    txt_path = tmp_path / "notes.txt"
    txt_path.write_text("not a pdf", encoding="utf-8")
    is_valid, err, _ = validate_pdf_file(txt_path)
    assert is_valid is False
    assert "extension" in (err or "").lower()


def test_empty_file_rejected(tmp_path: Path) -> None:
    empty_pdf = tmp_path / "empty.pdf"
    empty_pdf.write_bytes(b"")
    is_valid, err, _ = validate_pdf_file(empty_pdf)
    assert is_valid is False
    assert "empty" in (err or "").lower()


def test_corrupted_pdf_rejected(tmp_path: Path) -> None:
    bad_pdf = tmp_path / "corrupt.pdf"
    bad_pdf.write_bytes(b"%PDF-1.4\nnot really a valid pdf body")
    is_valid, err, _ = validate_pdf_file(bad_pdf)
    assert is_valid is False
    assert err is not None


def test_compute_sha256_deterministic(tmp_path: Path) -> None:
    f = tmp_path / "sample.pdf"
    _create_simple_pdf(f)
    h1 = compute_sha256(f)
    h2 = compute_sha256(f)
    assert len(h1) == 64
    assert h1 == h2

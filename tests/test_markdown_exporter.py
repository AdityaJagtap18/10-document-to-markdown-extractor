"""Tests for Markdown export and filename collision handling."""

from pathlib import Path

from src.markdown_exporter import normalize_markdown, resolve_output_path


def test_normalize_markdown_collapses_blank_lines() -> None:
    raw = "# Title\n\n\n\nParagraph one.\n\n\n\n\nParagraph two.\n\n"
    cleaned = normalize_markdown(raw)
    assert cleaned == "# Title\n\nParagraph one.\n\nParagraph two.\n"


def test_resolve_output_path_avoids_silent_overwrite(tmp_path: Path) -> None:
    first = resolve_output_path(tmp_path, "report", ".md", overwrite=False)
    first.write_text("first", encoding="utf-8")

    second = resolve_output_path(tmp_path, "report", ".md", overwrite=False)
    assert second != first
    assert second.name == "report_1.md"

    overwritten = resolve_output_path(tmp_path, "report", ".md", overwrite=True)
    assert overwritten == first

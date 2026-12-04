"""Markdown export utilities for Docling documents."""

import re
from pathlib import Path

from docling_core.types.doc import DoclingDocument, ImageRefMode


def normalize_markdown(text: str) -> str:
    """Clean excessive blank lines while preserving document structure."""
    # Collapse 3 or more consecutive newlines into 2 newlines
    cleaned = re.sub(r"\n{3,}", "\n\n", text)
    return cleaned.strip() + ("\n" if cleaned.strip() else "")


def resolve_output_path(
    output_dir: Path,
    base_stem: str,
    extension: str = ".md",
    overwrite: bool = False,
) -> Path:
    """Return a safe output path, appending a numeric suffix if overwrite is False."""
    output_dir.mkdir(parents=True, exist_ok=True)
    safe_stem = re.sub(r"[^A-Za-z0-9._-]+", "_", base_stem).strip("._") or "document"
    candidate = output_dir / f"{safe_stem}{extension}"
    if overwrite or not candidate.exists():
        return candidate

    counter = 1
    while True:
        candidate = output_dir / f"{safe_stem}_{counter}{extension}"
        if not candidate.exists():
            return candidate
        counter += 1


def export_document_to_markdown(
    document: DoclingDocument,
    output_path: Path,
    export_images: bool = False,
    assets_dir: Path | None = None,
) -> tuple[str, int]:
    """Export a DoclingDocument to a UTF-8 Markdown file.

    Returns:
        Tuple of (markdown_text, output_size_bytes).
    """
    if export_images and assets_dir is not None:
        doc_assets_dir = assets_dir / output_path.stem
        doc_assets_dir.mkdir(parents=True, exist_ok=True)
        rel_prefix = f"../assets/{output_path.stem}"
        raw_md = document.export_to_markdown(
            image_mode=ImageRefMode.REFERENCED,
            image_dir=doc_assets_dir,
            image_uri_prefix=rel_prefix,
        )
    else:
        raw_md = document.export_to_markdown(
            image_mode=ImageRefMode.PLACEHOLDER,
        )

    cleaned_md = normalize_markdown(raw_md)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(cleaned_md, encoding="utf-8")
    return cleaned_md, output_path.stat().st_size

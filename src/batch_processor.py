"""Batch PDF processing with failure isolation and deduplication."""

from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable

from src.config import ASSETS_OUTPUT_DIR, MARKDOWN_OUTPUT_DIR, METADATA_OUTPUT_DIR
from src.document_converter import (
    DoclingPdfConverter,
    PdfConversionResult,
    compute_sha256,
)


@dataclass
class BatchSummary:
    """Aggregate statistics computed from actual batch conversion results."""

    total_documents: int = 0
    successful_conversions: int = 0
    failed_conversions: int = 0
    skipped_duplicates: int = 0
    total_pages_processed: int = 0
    total_processing_duration_sec: float = 0.0
    average_processing_duration_sec: float = 0.0
    total_input_size_bytes: int = 0
    total_output_size_bytes: int = 0
    results: list[PdfConversionResult] = field(default_factory=list)


def scan_pdf_files(input_dir: Path, max_documents: int | None = None) -> list[Path]:
    """Return sorted PDF file paths in input_dir."""
    if not input_dir.exists():
        return []
    files = sorted(
        p for p in input_dir.iterdir() if p.is_file() and p.suffix.lower() == ".pdf"
    )
    if max_documents is not None and max_documents > 0:
        files = files[:max_documents]
    return files


def summarize_results(results: list[PdfConversionResult]) -> BatchSummary:
    """Compute BatchSummary strictly from actual conversion results."""
    total = len(results)
    successful = sum(1 for r in results if r.status in {"success", "partial_success"})
    failed = sum(1 for r in results if r.status == "failed")
    skipped = sum(1 for r in results if r.status == "skipped")
    total_pages = sum(r.page_count or 0 for r in results if r.status in {"success", "partial_success"})
    total_duration = round(sum(r.processing_duration_sec for r in results), 3)
    processed_count = successful + failed
    avg_duration = round(total_duration / processed_count, 3) if processed_count > 0 else 0.0
    total_in = sum(r.input_size_bytes for r in results)
    total_out = sum(r.output_size_bytes for r in results)

    return BatchSummary(
        total_documents=total,
        successful_conversions=successful,
        failed_conversions=failed,
        skipped_duplicates=skipped,
        total_pages_processed=total_pages,
        total_processing_duration_sec=total_duration,
        average_processing_duration_sec=avg_duration,
        total_input_size_bytes=total_in,
        total_output_size_bytes=total_out,
        results=results,
    )


class BatchProcessor:
    """Processes multiple PDFs sequentially while isolating individual failures."""

    def __init__(self, converter: DoclingPdfConverter) -> None:
        self.converter = converter

    def process_files(
        self,
        file_paths: list[Path],
        markdown_dir: Path = MARKDOWN_OUTPUT_DIR,
        metadata_dir: Path = METADATA_OUTPUT_DIR,
        assets_dir: Path = ASSETS_OUTPUT_DIR,
        overwrite: bool = False,
        allow_duplicates: bool = False,
        progress_callback: Callable[[int, int, PdfConversionResult], None] | None = None,
        start_callback: Callable[[int, int, Path], None] | None = None,
    ) -> BatchSummary:
        """Process a list of PDF paths one at a time, reusing the converter."""
        results: list[PdfConversionResult] = []
        seen_hashes: dict[str, str] = {}
        total = len(file_paths)

        for idx, file_path in enumerate(file_paths, start=1):
            path = Path(file_path)
            if start_callback:
                start_callback(idx, total, path)

            if not allow_duplicates and path.exists() and path.is_file() and path.stat().st_size > 0:
                file_hash = compute_sha256(path)
                if file_hash in seen_hashes:
                    skipped_res = PdfConversionResult(
                        status="skipped",
                        source_filename=path.name,
                        source_path=str(path),
                        sha256=file_hash,
                        input_size_bytes=path.stat().st_size,
                        error_details=f"Duplicate content of '{seen_hashes[file_hash]}' (SHA-256 match).",
                        docling_version=self.converter.docling_version,
                    )
                    results.append(skipped_res)
                    if progress_callback:
                        progress_callback(idx, total, skipped_res)
                    continue
                seen_hashes[file_hash] = path.name

            result = self.converter.convert_file(
                path,
                markdown_dir=markdown_dir,
                metadata_dir=metadata_dir,
                assets_dir=assets_dir,
                overwrite=overwrite,
            )
            results.append(result)
            if progress_callback:
                progress_callback(idx, total, result)

        return summarize_results(results)

    def process_directory(
        self,
        input_dir: Path,
        markdown_dir: Path = MARKDOWN_OUTPUT_DIR,
        metadata_dir: Path = METADATA_OUTPUT_DIR,
        assets_dir: Path = ASSETS_OUTPUT_DIR,
        overwrite: bool = False,
        allow_duplicates: bool = False,
        max_documents: int | None = None,
        progress_callback: Callable[[int, int, PdfConversionResult], None] | None = None,
    ) -> BatchSummary:
        """Scan input_dir for PDFs and process them."""
        files = scan_pdf_files(input_dir, max_documents=max_documents)
        return self.process_files(
            files,
            markdown_dir=markdown_dir,
            metadata_dir=metadata_dir,
            assets_dir=assets_dir,
            overwrite=overwrite,
            allow_duplicates=allow_duplicates,
            progress_callback=progress_callback,
        )

"""Core PDF validation and Docling-based PDF-to-Markdown conversion service."""

from dataclasses import dataclass, field
from datetime import datetime, timezone
import hashlib
import importlib.metadata
from pathlib import Path
import time

import pypdfium2
from docling.datamodel.accelerator_options import AcceleratorDevice, AcceleratorOptions
from docling.datamodel.base_models import ConversionStatus, InputFormat
from docling.datamodel.pipeline_options import (
    HeadingHierarchyOptions,
    PdfPipelineOptions,
    RapidOcrOptions,
    TableFormerMode,
    TableStructureOptions,
)
from docling.document_converter import DocumentConverter, PdfFormatOption

from src.config import (
    ALLOWED_EXTENSIONS,
    ASSETS_OUTPUT_DIR,
    MARKDOWN_OUTPUT_DIR,
    MAX_UPLOAD_SIZE_BYTES,
    METADATA_OUTPUT_DIR,
    ConversionConfig,
)
from src.markdown_exporter import export_document_to_markdown, resolve_output_path
from src.metadata_manager import ConversionMetadata, save_metadata


def get_docling_version() -> str:
    """Return the installed Docling package version."""
    try:
        return importlib.metadata.version("docling")
    except importlib.metadata.PackageNotFoundError:
        return "unknown"


def compute_sha256(file_path: Path) -> str:
    """Compute SHA-256 hex digest of a file using streaming reads."""
    digest = hashlib.sha256()
    with file_path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate_pdf_file(
    file_path: Path, max_size_bytes: int = MAX_UPLOAD_SIZE_BYTES
) -> tuple[bool, str | None, int | None]:
    """Validate that a file is a readable, non-empty PDF within size limits.

    Returns:
        Tuple of (is_valid, error_message, page_count).
    """
    if not file_path.exists() or not file_path.is_file():
        return False, f"File not found: {file_path}", None

    if file_path.suffix.lower() not in ALLOWED_EXTENSIONS:
        return False, f"Unsupported file extension '{file_path.suffix}'. Expected .pdf.", None

    size_bytes = file_path.stat().st_size
    if size_bytes == 0:
        return False, "File is empty (0 bytes).", None

    if size_bytes > max_size_bytes:
        max_mb = max_size_bytes // (1024 * 1024)
        return False, f"File exceeds maximum allowed size of {max_mb} MB.", None

    try:
        with file_path.open("rb") as handle:
            header = handle.read(5)
        if header != b"%PDF-":
            return False, "Invalid PDF header (missing %PDF- signature).", None
    except OSError as exc:
        return False, f"Unable to read file: {exc}", None

    try:
        pdf_doc = pypdfium2.PdfDocument(str(file_path))
        page_count = len(pdf_doc)
        pdf_doc.close()
        if page_count == 0:
            return False, "PDF contains 0 pages.", 0
        return True, None, page_count
    except Exception as exc:
        return False, f"Corrupted or unreadable PDF: {exc}", None


def detect_scanned_pdf(file_path: Path, sample_pages: int = 3) -> bool:
    """Heuristically detect whether a PDF lacks a native text layer."""
    try:
        pdf_doc = pypdfium2.PdfDocument(str(file_path))
        pages_to_check = min(len(pdf_doc), sample_pages)
        total_chars = 0
        for idx in range(pages_to_check):
            textpage = pdf_doc[idx].get_textpage()
            total_chars += len(textpage.get_text_range().strip())
        pdf_doc.close()
        return pages_to_check > 0 and (total_chars / pages_to_check) < 20
    except Exception:
        return False


@dataclass
class PdfConversionResult:
    """Structured result for a single PDF conversion."""

    status: str  # "success", "partial_success", "failed", "skipped"
    source_filename: str
    source_path: str
    output_filename: str | None = None
    output_path: str | None = None
    metadata_path: str | None = None
    sha256: str | None = None
    page_count: int | None = None
    processing_duration_sec: float = 0.0
    input_size_bytes: int = 0
    output_size_bytes: int = 0
    markdown: str = ""
    warnings: list[str] = field(default_factory=list)
    error_details: str | None = None
    docling_version: str = field(default_factory=get_docling_version)
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    ocr_used: bool = False


class DoclingPdfConverter:
    """Reusable Docling PDF-to-Markdown converter service."""

    def __init__(self, config: ConversionConfig | None = None) -> None:
        self.config = config or ConversionConfig()
        self.docling_version = get_docling_version()
        self._converter = self._build_converter(self.config)

    @staticmethod
    def _build_converter(config: ConversionConfig) -> DocumentConverter:
        """Instantiate DocumentConverter with explicit PdfPipelineOptions."""
        table_mode = (
            TableFormerMode.ACCURATE
            if config.table_mode.lower() == "accurate"
            else TableFormerMode.FAST
        )
        device_map = {
            "cpu": AcceleratorDevice.CPU,
            "cuda": AcceleratorDevice.CUDA,
            "auto": AcceleratorDevice.AUTO,
        }
        accel_device = device_map.get(config.device.lower(), AcceleratorDevice.CPU)

        pipeline_options = PdfPipelineOptions(
            do_ocr=config.do_ocr,
            ocr_options=RapidOcrOptions(force_full_page_ocr=config.force_full_page_ocr),
            do_table_structure=config.do_table_structure,
            table_structure_options=TableStructureOptions(
                do_cell_matching=config.do_cell_matching,
                mode=table_mode,
            ),
            heading_hierarchy_options=HeadingHierarchyOptions(
                enabled=config.enable_heading_hierarchy,
            ),
            accelerator_options=AcceleratorOptions(
                num_threads=config.num_threads,
                device=accel_device,
            ),
            generate_picture_images=config.export_images,
            do_picture_classification=False,
            do_picture_description=False,
            do_chart_extraction=False,
            do_code_enrichment=False,
            do_formula_enrichment=False,
            document_timeout=config.document_timeout,
        )

        return DocumentConverter(
            format_options={
                InputFormat.PDF: PdfFormatOption(pipeline_options=pipeline_options),
            }
        )

    def convert_file(
        self,
        input_path: Path,
        markdown_dir: Path = MARKDOWN_OUTPUT_DIR,
        metadata_dir: Path = METADATA_OUTPUT_DIR,
        assets_dir: Path = ASSETS_OUTPUT_DIR,
        overwrite: bool = False,
    ) -> PdfConversionResult:
        """Validate, convert, export Markdown, and save metadata for one PDF."""
        start_time = time.perf_counter()
        input_path = Path(input_path)
        input_size = input_path.stat().st_size if input_path.exists() and input_path.is_file() else 0

        is_valid, validation_error, pre_page_count = validate_pdf_file(input_path)
        if not is_valid:
            duration = round(time.perf_counter() - start_time, 3)
            result = PdfConversionResult(
                status="failed",
                source_filename=input_path.name,
                source_path=str(input_path),
                page_count=pre_page_count,
                processing_duration_sec=duration,
                input_size_bytes=input_size,
                error_details=validation_error,
                docling_version=self.docling_version,
            )
            self._write_sidecar(result, metadata_dir, input_path.stem)
            return result

        sha256 = compute_sha256(input_path)
        likely_scanned = detect_scanned_pdf(input_path)
        warnings: list[str] = []

        if likely_scanned and not self.config.do_ocr:
            warnings.append(
                "PDF appears to lack a native text layer, but OCR is disabled."
            )

        try:
            conv_res = self._converter.convert(str(input_path), raises_on_error=False)
            duration = round(time.perf_counter() - start_time, 3)

            for err in getattr(conv_res, "errors", []) or []:
                warnings.append(str(err))

            page_count = len(conv_res.pages) if getattr(conv_res, "pages", None) else pre_page_count

            if conv_res.status == ConversionStatus.FAILURE:
                err_msg = "; ".join(warnings) if warnings else "Docling returned FAILURE status."
                result = PdfConversionResult(
                    status="failed",
                    source_filename=input_path.name,
                    source_path=str(input_path),
                    sha256=sha256,
                    page_count=page_count,
                    processing_duration_sec=duration,
                    input_size_bytes=input_size,
                    warnings=warnings,
                    error_details=err_msg,
                    docling_version=self.docling_version,
                    ocr_used=bool(self.config.do_ocr and (likely_scanned or self.config.force_full_page_ocr)),
                )
                self._write_sidecar(result, metadata_dir, input_path.stem)
                return result

            out_md_path = resolve_output_path(
                markdown_dir, input_path.stem, extension=".md", overwrite=overwrite
            )
            markdown_text, output_size = export_document_to_markdown(
                conv_res.document,
                out_md_path,
                export_images=self.config.export_images,
                assets_dir=assets_dir,
            )

            ocr_used = bool(
                self.config.do_ocr and (likely_scanned or self.config.force_full_page_ocr)
            )
            if likely_scanned and self.config.do_ocr and not markdown_text.strip():
                warnings.append("OCR was enabled on scanned PDF, but extracted text is empty.")

            status_str = (
                "partial_success"
                if conv_res.status == ConversionStatus.PARTIAL_SUCCESS
                else "success"
            )

            result = PdfConversionResult(
                status=status_str,
                source_filename=input_path.name,
                source_path=str(input_path),
                output_filename=out_md_path.name,
                output_path=str(out_md_path),
                sha256=sha256,
                page_count=page_count,
                processing_duration_sec=duration,
                input_size_bytes=input_size,
                output_size_bytes=output_size,
                markdown=markdown_text,
                warnings=warnings,
                docling_version=self.docling_version,
                ocr_used=ocr_used,
            )
            meta_path = self._write_sidecar(result, metadata_dir, out_md_path.stem)
            result.metadata_path = str(meta_path)
            return result

        except Exception as exc:
            duration = round(time.perf_counter() - start_time, 3)
            result = PdfConversionResult(
                status="failed",
                source_filename=input_path.name,
                source_path=str(input_path),
                sha256=sha256,
                page_count=pre_page_count,
                processing_duration_sec=duration,
                input_size_bytes=input_size,
                warnings=warnings,
                error_details=f"{type(exc).__name__}: {exc}",
                docling_version=self.docling_version,
                ocr_used=bool(self.config.do_ocr and likely_scanned),
            )
            self._write_sidecar(result, metadata_dir, input_path.stem)
            return result

    def _write_sidecar(
        self, result: PdfConversionResult, metadata_dir: Path, stem: str
    ) -> Path:
        metadata = ConversionMetadata(
            original_filename=result.source_filename,
            original_file_hash=result.sha256 or "",
            conversion_timestamp=result.timestamp,
            docling_version=result.docling_version,
            page_count=result.page_count,
            processing_duration_sec=result.processing_duration_sec,
            output_markdown_filename=result.output_filename,
            conversion_status=result.status,
            warnings=result.warnings,
            error_details=result.error_details,
            ocr_enabled=self.config.do_ocr,
            ocr_used=result.ocr_used,
            input_size_bytes=result.input_size_bytes,
            output_size_bytes=result.output_size_bytes,
        )
        return save_metadata(metadata, metadata_dir, stem)

"""Single-command CLI for batch PDF-to-Markdown conversion using Docling."""

import argparse
from pathlib import Path
import sys

from src.batch_processor import BatchProcessor, scan_pdf_files
from src.config import (
    CONVERSION_SUMMARY_PATH,
    INPUT_DIR,
    OUTPUT_DIR,
    ConversionConfig,
)
from src.document_converter import DoclingPdfConverter, PdfConversionResult
from src.report_generator import save_conversion_summary


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Batch convert PDFs in an input directory to structured Markdown using Docling."
    )
    parser.add_argument(
        "--input-dir",
        type=Path,
        default=INPUT_DIR,
        help=f"Directory containing input PDFs (default: {INPUT_DIR})",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=OUTPUT_DIR,
        help=f"Base output directory for markdown/, metadata/, assets/ (default: {OUTPUT_DIR})",
    )
    parser.add_argument(
        "--no-ocr",
        action="store_true",
        help="Disable OCR for scanned pages.",
    )
    parser.add_argument(
        "--force-full-page-ocr",
        action="store_true",
        help="Force full-page OCR even when a native text layer is present.",
    )
    parser.add_argument(
        "--table-mode",
        choices=["accurate", "fast"],
        default="accurate",
        help="Docling TableFormer mode (default: accurate).",
    )
    parser.add_argument(
        "--device",
        choices=["cpu", "auto", "cuda"],
        default="cpu",
        help="Accelerator device (default: cpu).",
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Overwrite existing Markdown output files instead of creating unique names.",
    )
    parser.add_argument(
        "--allow-duplicates",
        action="store_true",
        help="Process duplicate PDFs (same SHA-256) instead of skipping them.",
    )
    parser.add_argument(
        "--export-images",
        action="store_true",
        help="Export extracted figures under output/assets/<doc_stem>/.",
    )
    parser.add_argument(
        "--max-docs",
        type=int,
        default=None,
        help="Maximum number of PDF documents to process.",
    )
    parser.add_argument(
        "--summary-path",
        type=Path,
        default=CONVERSION_SUMMARY_PATH,
        help=f"CSV path for conversion summary (default: {CONVERSION_SUMMARY_PATH})",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    pdf_files = scan_pdf_files(args.input_dir, max_documents=args.max_docs)
    if not pdf_files:
        print(f"No PDF files found in {args.input_dir}")
        return 0

    config = ConversionConfig(
        do_ocr=not args.no_ocr,
        force_full_page_ocr=args.force_full_page_ocr,
        table_mode=args.table_mode,
        device=args.device,
        export_images=args.export_images,
    )

    print(
        f"Initializing Docling converter (version={config.device}, ocr={config.do_ocr}, "
        f"table_mode={config.table_mode})..."
    )
    converter = DoclingPdfConverter(config=config)
    processor = BatchProcessor(converter=converter)

    markdown_dir = args.output_dir / "markdown"
    metadata_dir = args.output_dir / "metadata"
    assets_dir = args.output_dir / "assets"

    def on_progress(idx: int, total: int, res: PdfConversionResult) -> None:
        pages_str = f"{res.page_count}p" if res.page_count is not None else "?p"
        print(
            f"[{idx}/{total}] {res.source_filename} -> {res.status.upper()} "
            f"({pages_str}, {res.processing_duration_sec:.2f}s)"
        )
        if res.error_details:
            print(f"        Error: {res.error_details}")

    summary = processor.process_files(
        pdf_files,
        markdown_dir=markdown_dir,
        metadata_dir=metadata_dir,
        assets_dir=assets_dir,
        overwrite=args.overwrite,
        allow_duplicates=args.allow_duplicates,
        progress_callback=on_progress,
    )

    save_conversion_summary(summary.results, args.summary_path)

    print("\n--- Batch Summary ---")
    print(f"Total documents:        {summary.total_documents}")
    print(f"Successful conversions: {summary.successful_conversions}")
    print(f"Failed conversions:     {summary.failed_conversions}")
    print(f"Skipped duplicates:     {summary.skipped_duplicates}")
    print(f"Total pages processed:  {summary.total_pages_processed}")
    print(f"Total duration (s):     {summary.total_processing_duration_sec:.2f}")
    print(f"Average duration (s):   {summary.average_processing_duration_sec:.2f}")
    print(f"Total input size (KB):  {summary.total_input_size_bytes / 1024:.1f}")
    print(f"Total output size (KB): {summary.total_output_size_bytes / 1024:.1f}")
    print(f"Summary saved to:       {args.summary_path}")

    if summary.successful_conversions == 0 and summary.failed_conversions > 0:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

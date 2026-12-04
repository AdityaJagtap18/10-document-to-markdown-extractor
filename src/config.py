"""Configuration constants and defaults for the Document-to-Markdown Extractor."""

from dataclasses import dataclass
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_ROOT / "data"
INPUT_DIR = DATA_DIR / "input"
UPLOAD_DIR = DATA_DIR / "uploads"
OUTPUT_DIR = DATA_DIR / "output"
MARKDOWN_OUTPUT_DIR = OUTPUT_DIR / "markdown"
METADATA_OUTPUT_DIR = OUTPUT_DIR / "metadata"
ASSETS_OUTPUT_DIR = OUTPUT_DIR / "assets"

REPORTS_DIR = PROJECT_ROOT / "reports"
MANIFEST_PATH = INPUT_DIR / "manifest.csv"
CONVERSION_SUMMARY_PATH = REPORTS_DIR / "conversion_summary.csv"
QUALITY_EVALUATION_PATH = REPORTS_DIR / "quality_evaluation.csv"

ALLOWED_EXTENSIONS = {".pdf"}
MAX_UPLOAD_SIZE_MB = 100
MAX_UPLOAD_SIZE_BYTES = MAX_UPLOAD_SIZE_MB * 1024 * 1024

QUALITY_SCORE_SCALE = {
    1: "Poor - major omissions, broken structure, or unreadable output",
    2: "Fair - partial extraction with significant formatting or order issues",
    3: "Acceptable - core content extracted with minor layout or table issues",
    4: "Good - accurate text, headings, and tables with minimal issues",
    5: "Excellent - faithful extraction with clean hierarchy, tables, and reading order",
}


@dataclass
class ConversionConfig:
    """Configuration for the Docling PDF conversion pipeline."""

    do_ocr: bool = True
    force_full_page_ocr: bool = False
    do_table_structure: bool = True
    table_mode: str = "accurate"  # "accurate" or "fast"
    do_cell_matching: bool = True
    enable_heading_hierarchy: bool = True
    device: str = "cpu"  # "cpu", "auto", or "cuda"
    num_threads: int = 4
    export_images: bool = False
    document_timeout: float | None = 300.0

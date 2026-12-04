# Document-to-Markdown Extractor (POC 10)

A portfolio-ready PDF-to-Markdown conversion utility built with **Docling**, **Streamlit**, **pandas**, and **pytest**. It supports single-document and batch PDF conversion, layout-aware reading order, table structure recognition, OCR for scanned PDFs, JSON sidecar metadata, CSV reporting, ZIP export, and manual quality evaluation.

---

## 1. Business Problem

Organizations store technical reports, standards, research papers, and operational manuals in PDF format. Because PDFs are presentation-oriented rather than semantic, naive text extraction frequently breaks multi-column reading order, flattens tables into unreadable text, drops heading hierarchy, and fails completely on scanned documents.

## 2. Project Objective

Build a faithful, deterministic PDF-to-Markdown extraction utility using **Docling** that:
- Converts individual and batched PDFs into structured UTF-8 Markdown.
- Preserves headings, paragraphs, lists, tables, and multi-column reading order.
- Applies OCR to scanned/image-based PDFs while preferring native text on born-digital PDFs.
- Isolates individual document failures so batches never abort on a single bad file.
- Records conversion metadata, runtime statistics, and manual quality evaluations.
- Never uses an LLM to summarize, rewrite, or fabricate extracted content.

## 3. Architecture

```text
Input PDF(s) (data/input/ or User Upload)
   │
   ▼
Validation & Hashing (src/document_converter.py)
   ├─ Extension, size, %PDF- header, pypdfium2 readability check
   ├─ SHA-256 deduplication (src/batch_processor.py)
   └─ Native text-layer heuristic detection
   │
   ▼
Docling Conversion Pipeline (DocumentConverter + PdfPipelineOptions)
   ├─ Layout Recognition (docling-layout-heron)
   ├─ Reading-Order Detection & Heading Hierarchy
   ├─ Table Structure Recognition (TableFormer ACCURATE / FAST)
   └─ OCR for Scanned Pages (RapidOCR + onnxruntime)
   │
   ▼
Outputs & Reporting
   ├─ Markdown files (data/output/markdown/*.md)
   ├─ JSON sidecar metadata (data/output/metadata/*.json)
   ├─ Optional figure assets (data/output/assets/<stem>/)
   ├─ Batch summary CSV (reports/conversion_summary.csv)
   └─ Manual quality evaluation CSV (reports/quality_evaluation.csv)
```

## 4. Technology Stack

- **Python**: 3.12.3
- **Docling**: `2.156.0` (core document conversion engine)
- **ONNX Runtime**: `1.32.0` (inference backend for RapidOCR)
- **Streamlit**: `1.68.0` (5-page web interface)
- **pandas**: `3.1.2` (conversion summary and quality evaluation tables)
- **pytest**: `9.2.0` (automated unit and integration tests)
- **reportlab**: `5.1.3` (synthetic structured PDF generation for tests)
- **Standard Library**: `hashlib`, `zipfile`, `json`, `pathlib`, `argparse`

## 5. Docling Overview

This project uses Docling's current v2 API (`docling==2.156.0`):
- `DocumentConverter` configured with `InputFormat.PDF` and `PdfFormatOption(pipeline_options=PdfPipelineOptions(...))`.
- `TableStructureOptions(do_cell_matching=True, mode=TableFormerMode.ACCURATE)` for table recognition.
- `RapidOcrOptions` for OCR on scanned pages/regions.
- `HeadingHierarchyOptions(enabled=True)` for structured heading levels.
- `AcceleratorOptions(num_threads=4, device=AcceleratorDevice.CPU)` (with optional `auto` or `cuda`).
- Unnecessary enrichment models (picture description, picture classification, chart extraction, code/formula VLM enrichment) are explicitly disabled.

## 6. Dataset Sources and Licences

A curated dataset of **12 public technical PDFs** (244 total pages) is stored in `data/input/` and documented in `data/input/manifest.csv`:

| Filename | Publisher | License / Access | Pages |
|---|---|---|---|
| `arxiv_attention_is_all_you_need.pdf` | arXiv / Google Brain | arXiv non-exclusive open access | 15 |
| `arxiv_docling_technical_report.pdf` | arXiv / IBM Research | arXiv non-exclusive open access | 9 |
| `arxiv_rag_lewis_2020.pdf` | arXiv / Facebook AI Research | arXiv non-exclusive open access | 19 |
| `irs_form_w9_sample.pdf` | Internal Revenue Service (US) | US Government Public Domain | 6 |
| `nasa_scanned_apollo11_sample.pdf` | NASA NTRS (`19700026305`) | US Government Public Domain | 28 |
| `nih_sample_article.pdf` | arXiv / Meta AI Research | arXiv non-exclusive open access | 30 |
| `nist_ai_rmf_1_0.pdf` | NIST (`NIST.AI.100-1`) | US Government Public Domain | 48 |
| `nist_fips_197_aes.pdf` | NIST (`NIST.FIPS.197-upd1`) | US Government Public Domain | 46 |
| `nist_sp_800_63b_summary.pdf` | NIST (`NIST.SP.800-218`) | US Government Public Domain | 36 |
| `scanned_usgs_fact_sheet_image_only.pdf` | USGS (local 150 DPI image render) | US Government Public Domain | 2 |
| `usgs_fact_sheet.pdf` | U.S. Geological Survey (`fs20203001`) | US Government Public Domain | 4 |
| `w3c_wcag_quickref_sample.pdf` | W3C WAI | W3C Document License (Public) | 1 |

## 7. PDF Layout Types Tested

1. Single-column research papers with equations and references.
2. Multi-column technical reports and government fact sheets.
3. Government forms with boxed fields and multi-column instructions.
4. Standards with deep heading hierarchies, bulleted lists, and headers/footers.
5. Simple and complex multi-page tables (including merged-cell headers).
6. Scanned historical typewriter documents (`nasa_scanned_apollo11_sample.pdf`).
7. Pure image-only PDFs with zero native text layer (`scanned_usgs_fact_sheet_image_only.pdf`).

## 8. Conversion Pipeline

1. **Validation**: `validate_pdf_file` checks file existence, `.pdf` extension, non-empty size, `%PDF-` signature, and readable pages via `pypdfium2`.
2. **Hashing**: `compute_sha256` computes a streaming SHA-256 digest for metadata and batch deduplication.
3. **Conversion**: A single `DoclingPdfConverter` instance is reused across batch documents to avoid reloading models.
4. **Export**: Markdown is normalized (collapsing 3+ blank lines to 2) and saved in UTF-8 alongside a JSON metadata sidecar.

## 9. OCR Configuration

- **Born-digital PDFs**: `do_ocr=True` with `force_full_page_ocr=False` uses native PDF text tokens when a reliable text layer is present, avoiding unnecessary OCR overhead.
- **Scanned PDFs**: `RapidOcrOptions` (backed by `onnxruntime`) extracts text from page bitmaps when the native text layer is absent or sparse.
- `detect_scanned_pdf` inspects the first few pages via `pypdfium2` to flag image-only documents and record `ocr_used` in metadata and warnings if OCR is disabled.

## 10. Table Extraction

- Enabled via `do_table_structure=True` and `TableStructureOptions(do_cell_matching=True, mode=TableFormerMode.ACCURATE)`.
- Simple and standard multi-column tables (e.g., `w3c_wcag_quickref_sample.pdf`, `usgs_fact_sheet.pdf`) are extracted cleanly into Markdown pipe tables.
- Complex tables with multi-row merged headers or >1024 decode steps trigger Docling warnings and may flatten sub-headers or fall back to single-cell text (documented in `reports/quality_evaluation.csv`).

## 11. Markdown Export

- Output directory: `data/output/markdown/`
- Metadata sidecars: `data/output/metadata/`
- Optional figure assets: `data/output/assets/<doc_stem>/` (when `--export-images` or UI checkbox is enabled).
- Duplicate output filenames are never silently overwritten unless `--overwrite` is explicitly set; unique numeric suffixes (`_1`, `_2`) are appended automatically.

## 12. Batch Processing

`src/batch_processor.py` processes PDFs one at a time, skipping duplicate SHA-256 hashes by default, isolating errors per file, and generating `reports/conversion_summary.csv` with per-document and aggregate metrics.

## 13. Quality Evaluation Methodology

Manual quality evaluation is recorded in `reports/quality_evaluation.csv` on a **1–5 scale** (1 = Poor, 2 = Fair, 3 = Acceptable, 4 = Good, 5 = Excellent) across:
- Text extraction quality
- Heading preservation
- Table preservation
- Reading-order quality
- OCR quality (where applicable)

Seven representative documents spanning simple tables, multi-column layouts, complex standards, merged-cell tables, and scanned/image-only PDFs were manually inspected.

## 14. Known Extraction Limitations

- **Table of Contents dot-leaders**: TOC pages with dotted leader lines (e.g., NIST standards, scanned NASA reports) are sometimes interpreted as multi-column tables.
- **Merged-row table headers**: Sub-row headers in complex benchmark tables can collapse into space-separated values within a single cell.
- **Very dense tables**: Tables exceeding TableFormer's 1024-step decode limit fall back to single-cell text (observed on page 21 of `nasa_scanned_apollo11_sample.pdf`).
- **OCR spacing on degraded scans**: Pure image-only or typewriter scans can exhibit minor word merges (`segmentedblue`) or character substitutions.

## 15. Project Structure

```text
10-document-to-markdown-extractor/
├── app.py
├── run_batch.py
├── pyproject.toml
├── requirements.txt
├── README.md
├── .gitignore
├── .streamlit/
│   └── config.toml
├── data/
│   ├── input/
│   │   ├── manifest.csv
│   │   └── *.pdf
│   └── output/
│       ├── markdown/
│       ├── metadata/
│       └── assets/
├── reports/
│   ├── conversion_summary.csv
│   └── quality_evaluation.csv
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── document_converter.py
│   ├── batch_processor.py
│   ├── markdown_exporter.py
│   ├── metadata_manager.py
│   ├── quality_evaluator.py
│   └── report_generator.py
└── tests/
    ├── test_file_validation.py
    ├── test_document_converter.py
    ├── test_markdown_exporter.py
    ├── test_batch_processor.py
    └── test_report_generator.py
```

## 16. Installation

```bash
cd ~/Desktop/10-document-to-markdown-extractor
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

### Pre-downloading Model Assets & Offline Execution

On the first run, Docling downloads layout (`docling-layout-heron`), TableFormer, and RapidOCR model assets into `~/.cache/docling/models` and `~/.cache/huggingface`. To pre-download them explicitly (recommended, with `HF_HUB_DISABLE_XET=1` to avoid Xet transport stalls on restricted networks):

```bash
source .venv/bin/activate
HF_HUB_DISABLE_XET=1 docling-tools models download layout tableformer rapidocr
```

Once cached, the application can run offline without downloading models again.

## 17. Execution Commands

### Batch CLI Execution

```bash
source .venv/bin/activate
python run_batch.py
```

Common options:
```bash
python run_batch.py --input-dir data/input --output-dir data/output --table-mode accurate --device auto --overwrite
python run_batch.py --no-ocr --max-docs 5
```

### Run Automated Tests

```bash
source .venv/bin/activate
pytest -v
```

## 18. Streamlit Startup

```bash
source .venv/bin/activate
streamlit run app.py
```

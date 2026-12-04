"""Streamlit interface for the Docling Document-to-Markdown Extractor."""

import json
from pathlib import Path

import pandas as pd
import streamlit as st

from src.batch_processor import BatchProcessor, scan_pdf_files, summarize_results
from src.config import (
    ASSETS_OUTPUT_DIR,
    CONVERSION_SUMMARY_PATH,
    INPUT_DIR,
    MANIFEST_PATH,
    MARKDOWN_OUTPUT_DIR,
    MAX_UPLOAD_SIZE_BYTES,
    MAX_UPLOAD_SIZE_MB,
    METADATA_OUTPUT_DIR,
    QUALITY_EVALUATION_PATH,
    QUALITY_SCORE_SCALE,
    UPLOAD_DIR,
    ConversionConfig,
)
from src.document_converter import (
    DoclingPdfConverter,
    PdfConversionResult,
    compute_sha256,
    validate_pdf_file,
)
from src.metadata_manager import load_all_metadata
from src.quality_evaluator import load_quality_evaluation
from src.report_generator import create_markdown_zip_bytes, save_conversion_summary

st.set_page_config(
    page_title="Document-to-Markdown Extractor",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    .stApp { background-color: #FFFFFF; color: #1F2937; }
    section[data-testid="stSidebar"] { background-color: #F4F6F8; }
    .metric-card {
        background-color: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-radius: 6px;
        padding: 12px 16px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_resource(show_spinner="Initializing Docling pipeline...")
def get_converter(
    do_ocr: bool,
    table_mode: str,
    export_images: bool,
    device: str,
) -> DoclingPdfConverter:
    config = ConversionConfig(
        do_ocr=do_ocr,
        table_mode=table_mode,
        export_images=export_images,
        device=device,
    )
    return DoclingPdfConverter(config=config)


def load_summary_df() -> pd.DataFrame:
    if CONVERSION_SUMMARY_PATH.exists():
        return pd.read_csv(CONVERSION_SUMMARY_PATH, encoding="utf-8")
    return pd.DataFrame()


def find_metadata_for_markdown(md_filename: str) -> dict | None:
    stem = Path(md_filename).stem
    meta_file = METADATA_OUTPUT_DIR / f"{stem}.json"
    if meta_file.exists():
        try:
            return json.loads(meta_file.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            return None
    return None


def save_uploaded_file(uploaded_file) -> tuple[Path | None, str | None]:
    """Validate and persist an uploaded PDF to UPLOAD_DIR."""
    name = Path(uploaded_file.name).name
    if not name.lower().endswith(".pdf"):
        return None, f"Rejected '{name}': only .pdf files are accepted."
    raw_bytes = uploaded_file.getvalue()
    if len(raw_bytes) == 0:
        return None, f"Rejected '{name}': file is empty (0 bytes)."
    if len(raw_bytes) > MAX_UPLOAD_SIZE_BYTES:
        return None, f"Rejected '{name}': exceeds {MAX_UPLOAD_SIZE_MB} MB limit."

    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    target = UPLOAD_DIR / name
    if target.exists():
        stem = target.stem
        counter = 1
        while (UPLOAD_DIR / f"{stem}_{counter}.pdf").exists():
            counter += 1
        target = UPLOAD_DIR / f"{stem}_{counter}.pdf"

    target.write_bytes(raw_bytes)
    is_valid, err, _ = validate_pdf_file(target)
    if not is_valid:
        target.unlink(missing_ok=True)
        return None, f"Rejected '{name}': {err}"
    return target, None


def render_sidebar() -> tuple[str, dict]:
    st.sidebar.title("PDF-to-Markdown")
    st.sidebar.caption("Docling Conversion Utility")
    page = st.sidebar.radio(
        "Navigation",
        [
            "Document Upload",
            "Batch Conversion",
            "Markdown Preview",
            "Quality Evaluation",
            "Export",
        ],
    )

    st.sidebar.divider()
    st.sidebar.subheader("Pipeline Settings")
    do_ocr = st.sidebar.checkbox("Enable OCR (for scanned PDFs)", value=True)
    table_mode = st.sidebar.selectbox("Table Structure Mode", ["accurate", "fast"], index=0)
    export_images = st.sidebar.checkbox("Export Extracted Images", value=False)
    overwrite = st.sidebar.checkbox("Overwrite Existing Outputs", value=False)
    device = st.sidebar.selectbox("Accelerator Device", ["cpu", "auto", "cuda"], index=1)

    settings = {
        "do_ocr": do_ocr,
        "table_mode": table_mode,
        "export_images": export_images,
        "overwrite": overwrite,
        "device": device,
    }
    return page, settings


def page_document_upload(settings: dict) -> None:
    st.header("Document Upload")
    st.write(
        "Upload one or more PDF files or select sample documents from `data/input/` to convert into structured Markdown."
    )

    uploaded_files = st.file_uploader(
        "Upload PDF file(s)",
        type=["pdf"],
        accept_multiple_files=True,
    )

    sample_pdfs = scan_pdf_files(INPUT_DIR)
    sample_names = [p.name for p in sample_pdfs]
    selected_samples = st.multiselect(
        "Select sample PDFs from data/input/",
        options=sample_names,
        default=[],
    )

    if st.button("Start Conversion", type="primary"):
        targets: list[Path] = []
        seen_hashes: set[str] = set()
        validation_errors: list[str] = []

        if uploaded_files:
            seen_names: set[str] = set()
            for uf in uploaded_files:
                if uf.name in seen_names:
                    validation_errors.append(f"Skipped duplicate upload filename: '{uf.name}'.")
                    continue
                seen_names.add(uf.name)
                saved_path, err = save_uploaded_file(uf)
                if err:
                    validation_errors.append(err)
                elif saved_path:
                    file_hash = compute_sha256(saved_path)
                    if file_hash in seen_hashes:
                        validation_errors.append(f"Skipped duplicate content: '{uf.name}'.")
                    else:
                        seen_hashes.add(file_hash)
                        targets.append(saved_path)

        for name in selected_samples:
            sample_path = INPUT_DIR / name
            if sample_path.exists():
                file_hash = compute_sha256(sample_path)
                if file_hash in seen_hashes:
                    validation_errors.append(f"Skipped duplicate content: '{name}'.")
                else:
                    seen_hashes.add(file_hash)
                    targets.append(sample_path)

        for msg in validation_errors:
            st.warning(msg)

        if not targets:
            st.info("No valid PDF files selected for conversion.")
            return

        converter = get_converter(
            settings["do_ocr"],
            settings["table_mode"],
            settings["export_images"],
            settings["device"],
        )
        processor = BatchProcessor(converter=converter)
        progress_bar = st.progress(0.0)
        status_text = st.empty()

        def on_start(idx: int, total: int, path: Path) -> None:
            status_text.info(f"Converting {idx}/{total}: {path.name}...")

        def on_progress(idx: int, total: int, res: PdfConversionResult) -> None:
            progress_bar.progress(idx / total)
            status_text.text(f"Processed {idx}/{total}: {res.source_filename} ({res.status})")

        with st.spinner("Running Docling conversion pipeline..."):
            summary = processor.process_files(
                targets,
                markdown_dir=MARKDOWN_OUTPUT_DIR,
                metadata_dir=METADATA_OUTPUT_DIR,
                assets_dir=ASSETS_OUTPUT_DIR,
                overwrite=settings["overwrite"],
                progress_callback=on_progress,
                start_callback=on_start,
            )

        # Merge with existing summary CSV if present
        existing_df = load_summary_df()
        new_df = save_conversion_summary(summary.results, CONVERSION_SUMMARY_PATH)
        if not existing_df.empty:
            combined = pd.concat([existing_df, new_df], ignore_index=True)
            combined.to_csv(CONVERSION_SUMMARY_PATH, index=False, encoding="utf-8")

        st.success(
            f"Completed: {summary.successful_conversions} succeeded, "
            f"{summary.failed_conversions} failed, {summary.skipped_duplicates} skipped "
            f"in {summary.total_processing_duration_sec:.2f}s."
        )

        for res in summary.results:
            if res.status in {"success", "partial_success"}:
                with st.expander(f"{res.source_filename} -> {res.output_filename}"):
                    st.write(
                        f"Pages: {res.page_count} | Duration: {res.processing_duration_sec:.2f}s | "
                        f"Output size: {res.output_size_bytes} bytes"
                    )
                    if res.warnings:
                        st.warning("Warnings: " + "; ".join(res.warnings))
                    st.markdown(res.markdown[:3000])
            else:
                st.error(f"{res.source_filename} ({res.status}): {res.error_details}")


def page_batch_conversion(settings: dict) -> None:
    st.header("Batch Conversion")
    df = load_summary_df()

    col_run1, col_run2 = st.columns([1, 1])
    with col_run1:
        if st.button("Run Full Batch on data/input/", type="primary"):
            converter = get_converter(
                settings["do_ocr"],
                settings["table_mode"],
                settings["export_images"],
                settings["device"],
            )
            processor = BatchProcessor(converter=converter)
            progress_bar = st.progress(0.0)
            status_text = st.empty()

            def on_progress(idx: int, total: int, res: PdfConversionResult) -> None:
                progress_bar.progress(idx / total)
                status_text.text(f"[{idx}/{total}] {res.source_filename}: {res.status}")

            summary = processor.process_directory(
                INPUT_DIR,
                markdown_dir=MARKDOWN_OUTPUT_DIR,
                metadata_dir=METADATA_OUTPUT_DIR,
                assets_dir=ASSETS_OUTPUT_DIR,
                overwrite=settings["overwrite"],
                progress_callback=on_progress,
            )
            save_conversion_summary(summary.results, CONVERSION_SUMMARY_PATH)
            st.success("Batch conversion complete.")
            df = load_summary_df()

    with col_run2:
        if not df.empty and "status" in df.columns:
            failed_rows = df[df["status"] == "failed"]
            if not failed_rows.empty and st.button("Rerun Failed Conversions"):
                failed_files = []
                for fname in failed_rows["source_filename"].dropna().unique():
                    candidate = INPUT_DIR / fname
                    if not candidate.exists():
                        candidate = UPLOAD_DIR / fname
                    if candidate.exists():
                        failed_files.append(candidate)
                if failed_files:
                    converter = get_converter(
                        settings["do_ocr"],
                        settings["table_mode"],
                        settings["export_images"],
                        settings["device"],
                    )
                    processor = BatchProcessor(converter=converter)
                    summary = processor.process_files(
                        failed_files,
                        markdown_dir=MARKDOWN_OUTPUT_DIR,
                        metadata_dir=METADATA_OUTPUT_DIR,
                        assets_dir=ASSETS_OUTPUT_DIR,
                        overwrite=True,
                    )
                    new_df = save_conversion_summary(summary.results, CONVERSION_SUMMARY_PATH)
                    st.info(f"Reran {len(failed_files)} failed file(s).")
                    df = new_df
                else:
                    st.warning("No failed source files found on disk to rerun.")

    if df.empty:
        st.info("No batch conversion summary found yet. Run a conversion or `python run_batch.py`.")
        return

    total_docs = len(df)
    succ_docs = int(df["status"].isin(["success", "partial_success"]).sum())
    fail_docs = int((df["status"] == "failed").sum())
    total_time = float(df["processing_duration_sec"].fillna(0).sum())

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Total Documents", total_docs)
    m2.metric("Successful", succ_docs)
    m3.metric("Failed", fail_docs)
    m4.metric("Total Processing Time (s)", f"{total_time:.2f}")

    display_cols = [
        c
        for c in [
            "source_filename",
            "status",
            "page_count",
            "processing_duration_sec",
            "input_size_bytes",
            "output_size_bytes",
            "ocr_used",
            "error_details",
        ]
        if c in df.columns
    ]
    st.dataframe(df[display_cols], use_container_width=True)


def page_markdown_preview() -> None:
    st.header("Markdown Preview")
    if not MARKDOWN_OUTPUT_DIR.exists():
        st.info("No Markdown outputs found in `data/output/markdown/`.")
        return

    md_files = sorted(p.name for p in MARKDOWN_OUTPUT_DIR.glob("*.md") if p.is_file())
    if not md_files:
        st.info("No Markdown files available yet. Convert a PDF first.")
        return

    selected = st.selectbox("Select Converted Document", md_files)
    md_path = MARKDOWN_OUTPUT_DIR / selected
    md_text = md_path.read_text(encoding="utf-8")
    meta = find_metadata_for_markdown(selected)

    if meta:
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Original PDF", meta.get("original_filename", "Unknown"))
        c2.metric("Pages", meta.get("page_count", "-"))
        c3.metric("Duration (s)", meta.get("processing_duration_sec", "-"))
        c4.metric("OCR Used", "Yes" if meta.get("ocr_used") else "No")
        with st.expander("Conversion Metadata (JSON)"):
            st.json(meta)

    st.download_button(
        label="Download Markdown",
        data=md_text.encode("utf-8"),
        file_name=selected,
        mime="text/markdown",
    )

    tab_rendered, tab_raw = st.tabs(["Rendered Markdown", "Raw Markdown Source"])
    with tab_rendered:
        st.markdown(md_text)
    with tab_raw:
        st.code(md_text, language="markdown")


def page_quality_evaluation() -> None:
    st.header("Quality Evaluation")
    st.info(
        "Note: Scores below are manual human inspection ratings (1-5 scale), "
        "distinct from automated conversion runtime statistics."
    )

    with st.expander("Scoring Scale (1-5)"):
        for score, desc in QUALITY_SCORE_SCALE.items():
            st.write(f"**{score}**: {desc}")

    q_df = load_quality_evaluation(QUALITY_EVALUATION_PATH)
    if q_df.empty:
        st.warning("No manual quality evaluation records found in `reports/quality_evaluation.csv`.")
        return

    st.subheader("Manual Evaluation Matrix")
    st.dataframe(q_df, use_container_width=True)

    st.subheader("Inspect Evaluated Document")
    doc_names = q_df["Document"].dropna().tolist()
    if doc_names:
        selected_doc = st.selectbox("Select Document to Inspect", doc_names)
        row = q_df[q_df["Document"] == selected_doc].iloc[0]
        st.write(f"**Layout type:** {row.get('Layout type', '')}")
        st.write(f"**Issues observed:** {row.get('Issues observed', '')}")
        st.write(f"**Overall manual assessment:** {row.get('Overall manual assessment', '')}")

        stem = Path(selected_doc).stem
        md_candidate = MARKDOWN_OUTPUT_DIR / f"{stem}.md"
        if md_candidate.exists():
            md_content = md_candidate.read_text(encoding="utf-8")
            with st.expander("Extracted Markdown Snippet (first 4000 chars)"):
                st.code(md_content[:4000], language="markdown")

            # Show table blocks if present
            table_lines = [ln for ln in md_content.splitlines() if ln.strip().startswith("|")]
            if table_lines:
                with st.expander("Extracted Markdown Table Lines (sample)"):
                    st.code("\n".join(table_lines[:40]), language="markdown")


def page_export() -> None:
    st.header("Export")
    st.write("Download individual Markdown files, a ZIP bundle, conversion reports, and metadata.")

    md_files = (
        sorted(p.name for p in MARKDOWN_OUTPUT_DIR.glob("*.md") if p.is_file())
        if MARKDOWN_OUTPUT_DIR.exists()
        else []
    )

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Markdown Files")
        if md_files:
            chosen_md = st.selectbox("Select Markdown file", md_files)
            chosen_path = MARKDOWN_OUTPUT_DIR / chosen_md
            st.download_button(
                label=f"Download {chosen_md}",
                data=chosen_path.read_bytes(),
                file_name=chosen_md,
                mime="text/markdown",
            )

            zip_bytes = create_markdown_zip_bytes(MARKDOWN_OUTPUT_DIR)
            st.download_button(
                label=f"Download All Markdown Files as ZIP ({len(md_files)} files)",
                data=zip_bytes,
                file_name="extracted_markdown_bundle.zip",
                mime="application/zip",
            )
        else:
            st.info("No Markdown files available for export yet.")

    with col2:
        st.subheader("Reports & Metadata")
        if CONVERSION_SUMMARY_PATH.exists():
            st.download_button(
                label="Download Conversion Summary CSV",
                data=CONVERSION_SUMMARY_PATH.read_bytes(),
                file_name="conversion_summary.csv",
                mime="text/csv",
            )
        if QUALITY_EVALUATION_PATH.exists():
            st.download_button(
                label="Download Quality Evaluation CSV",
                data=QUALITY_EVALUATION_PATH.read_bytes(),
                file_name="quality_evaluation.csv",
                mime="text/csv",
            )
        if MANIFEST_PATH.exists():
            st.download_button(
                label="Download Input Manifest CSV",
                data=MANIFEST_PATH.read_bytes(),
                file_name="manifest.csv",
                mime="text/csv",
            )

        all_meta = load_all_metadata(METADATA_OUTPUT_DIR)
        if all_meta:
            st.download_button(
                label=f"Download All Conversion Metadata JSON ({len(all_meta)} records)",
                data=json.dumps(all_meta, indent=2, ensure_ascii=False).encode("utf-8"),
                file_name="conversion_metadata.json",
                mime="application/json",
            )


def main() -> None:
    page, settings = render_sidebar()
    if page == "Document Upload":
        page_document_upload(settings)
    elif page == "Batch Conversion":
        page_batch_conversion(settings)
    elif page == "Markdown Preview":
        page_markdown_preview()
    elif page == "Quality Evaluation":
        page_quality_evaluation()
    elif page == "Export":
        page_export()


if __name__ == "__main__":
    main()

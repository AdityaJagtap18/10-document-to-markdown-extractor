"""Manual conversion quality evaluation helpers."""

from pathlib import Path

import pandas as pd

from src.config import QUALITY_EVALUATION_PATH

QUALITY_COLUMNS = [
    "Document",
    "Layout type",
    "Text extraction quality",
    "Heading preservation",
    "Table preservation",
    "Reading-order quality",
    "OCR quality",
    "Issues observed",
    "Overall manual assessment",
]


def load_quality_evaluation(csv_path: Path = QUALITY_EVALUATION_PATH) -> pd.DataFrame:
    """Load the manual quality evaluation CSV if it exists."""
    if not csv_path.exists():
        return pd.DataFrame(columns=QUALITY_COLUMNS)
    return pd.read_csv(csv_path, encoding="utf-8")


def save_quality_evaluation(
    df: pd.DataFrame, csv_path: Path = QUALITY_EVALUATION_PATH
) -> Path:
    """Save the manual quality evaluation DataFrame to CSV."""
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(csv_path, index=False, encoding="utf-8")
    return csv_path

"""Save tables to CSV or Excel files."""

from pathlib import Path

import pandas as pd


def save_table(df: pd.DataFrame, path: str | Path) -> Path:
    """Save a table to a CSV or Excel file, chosen by the extension."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    if path.suffix == ".csv":
        df.to_csv(path, index=False)
    elif path.suffix == ".xlsx":
        df.to_excel(path, index=False, engine="openpyxl")
    else:
        raise ValueError(
            f"Unsupported file type '{path.suffix}'. Use .csv or .xlsx"
        )

    return path

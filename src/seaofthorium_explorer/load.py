"""Read Sea of Thorium Excel files into tidy pandas tables."""

from pathlib import Path

import pandas as pd

# Columns we keep from the "data" sheet, and their new short names
COLUMNS = {
    "cruise_ID": "cruise",
    "station_ID": "station",
    "lat_decimal_degrees": "lat",
    "lon_decimal_degrees": "lon",
    "year": "year",
    "month": "month",
    "day": "day",
    "depth(m)": "depth_m",
    "238U(dpm/L)": "u238",
    "uncert_238U": "u238_unc",
    "total_234Th(dpm/L)": "th234_total",
    "uncert_total234Th": "th234_total_unc",
}

# Value used in the files to mark missing data
MISSING = -999


def read_metadata(path: str | Path) -> dict:
    """Read the metadata sheet of one dataset file as a dictionary."""
    meta = pd.read_excel(path, sheet_name="metadata", header=None, index_col=0)
    return meta.iloc[:, 0].to_dict()


def normalize_ocean(text: object) -> str:
    """Return the ocean name in lower case, fixing the 'Artic' typo."""
    return str(text).strip().lower().replace("artic", "arctic")


def load_dataset(path: str | Path) -> pd.DataFrame:
    """Read the data sheet of one dataset file, with short column names."""
    path = Path(path)
    df = pd.read_excel(path, sheet_name="data", na_values=[MISSING])
    df = df.rename(columns=COLUMNS)
    df = df.reindex(columns=list(COLUMNS.values()))
    df.insert(0, "dataset_id", int(path.stem.split("_")[1]))
    df["date"] = pd.to_datetime(df[["year", "month", "day"]], errors="coerce")
    df["ocean"] = normalize_ocean(read_metadata(path).get("Ocean", ""))
    return df


def load_all(paths: list[Path]) -> pd.DataFrame:
    """Read several dataset files and stack them in one table."""
    return pd.concat([load_dataset(p) for p in paths], ignore_index=True)

"""Tests for the load module, using small fake Excel files."""

import pandas as pd

from seaofthorium_explorer.load import (
    COLUMNS,
    load_all,
    load_dataset,
    normalize_ocean,
)


def make_fake_excel(path, lat, th234):
    """Write an Excel file with the same sheets as Sea of Thorium."""
    data = pd.DataFrame(
        {
            "cruise_ID": ["LMG0901", "LMG0901"],
            "station_ID": [600040, 600040],
            "lat_decimal_degrees": [lat, lat],
            "lon_decimal_degrees": [-64.4, -64.4],
            "month": [1, 1],
            "day": [6, 6],
            "year": [2009, 2009],
            "depth(m)": [2, 20],
            "bottom_depth(m)": [-999, -999],
            "238U(dpm/L)": [2.34, 2.37],
            "uncert_238U": [0.047, 0.047],
            "total_234Th(dpm/L)": [th234, -999],
            "uncert_total234Th": [0.05, 0.05],
        }
    )
    metadata = pd.DataFrame(
        {"REFERENCE_USE": ["INFO", "Ocean"], "0001": [None, "Southern Ocean"]}
    )
    with pd.ExcelWriter(path) as writer:
        metadata.to_excel(writer, sheet_name="metadata", index=False)
        data.to_excel(writer, sheet_name="data", index=False)


def test_load_dataset_keeps_and_renames_columns(tmp_path):
    path = tmp_path / "dataset_7.xlsx"
    make_fake_excel(path, lat=-64.9, th234=1.78)

    df = load_dataset(path)

    assert list(df.columns) == [
        "dataset_id",
        *COLUMNS.values(),
        "date",
        "ocean",
    ]
    assert (df["dataset_id"] == 7).all()
    assert str(df.loc[0, "date"].date()) == "2009-01-06"


def test_minus_999_becomes_missing(tmp_path):
    path = tmp_path / "dataset_1.xlsx"
    make_fake_excel(path, lat=-64.9, th234=1.78)

    df = load_dataset(path)

    assert df["th234_total"].isna().sum() == 1


def test_load_all_stacks_files(tmp_path):
    paths = [tmp_path / "dataset_1.xlsx", tmp_path / "dataset_2.xlsx"]
    make_fake_excel(paths[0], lat=-64.9, th234=1.78)
    make_fake_excel(paths[1], lat=36.0, th234=2.10)

    df = load_all(paths)

    assert len(df) == 4
    assert sorted(df["dataset_id"].unique()) == [1, 2]


def test_ocean_comes_from_metadata(tmp_path):
    path = tmp_path / "dataset_1.xlsx"
    make_fake_excel(path, lat=-64.9, th234=1.78)

    df = load_dataset(path)

    assert (df["ocean"] == "southern ocean").all()


def test_normalize_ocean_fixes_typo():
    assert normalize_ocean(" Artic Ocean and Pacific Ocean") == (
        "arctic ocean and pacific ocean"
    )

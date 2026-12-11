"""Tests for download_many, save_table and search, without internet."""

import pandas as pd
import pytest

from seaofthorium_explorer import download, search
from seaofthorium_explorer.download import SotDownloadError, download_many
from seaofthorium_explorer.query import ThoriumQuery
from seaofthorium_explorer.save import save_table


# ---------- Test 1: download_many skips the datasets that fail ----------
def test_download_many_skips_failures(tmp_path, monkeypatch, capsys):
    def fake_download(dataset_id, folder, pause):
        if dataset_id == 2:
            raise SotDownloadError("status 404")
        return tmp_path / f"dataset_{dataset_id}.xlsx"

    monkeypatch.setattr(download, "download_dataset", fake_download)

    paths = download_many([1, 2, 3], tmp_path, pause=0)

    assert [p.name for p in paths] == ["dataset_1.xlsx", "dataset_3.xlsx"]
    assert "Skipping dataset 2" in capsys.readouterr().out


# ---------- Tests 2 and 3: save_table ----------
@pytest.mark.parametrize("name", ["result.csv", "result.xlsx"])
def test_save_table(tmp_path, name):
    df = pd.DataFrame({"lat": [36.0], "th234_total": [2.1]})
    assert save_table(df, tmp_path / "sub" / name).exists()


def test_save_table_bad_extension(tmp_path):
    with pytest.raises(ValueError):
        save_table(pd.DataFrame(), tmp_path / "result.pdf")


# ---------- Test 4: search chains download, load and filter ----------
def test_search_chains_the_steps(monkeypatch):
    table = pd.DataFrame(
        {
            "lat": [-64.9, 36.0],
            "lon": [-64.4, -10.0],
            "year": [2009, 1997],
            "ocean": ["southern ocean", "atlantic ocean"],
        }
    )
    monkeypatch.setattr(search, "download_many", lambda ids, folder: ["fake"])
    monkeypatch.setattr(search, "load_all", lambda paths: table)

    result = search.search(ThoriumQuery(ocean="atlantic"))

    assert list(result["year"]) == [1997]

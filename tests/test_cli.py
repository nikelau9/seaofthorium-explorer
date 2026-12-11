"""Tests for the command-line interface, without connecting to the web."""

import pandas as pd

from seaofthorium_explorer import cli


def fake_search(query, dataset_ids):
    """Imitate search() with two fixed rows."""
    return pd.DataFrame(
        {"year": [2009, 2010], "ocean": ["southern ocean"] * 2}
    )


def test_cli_saves_file(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(cli, "search", fake_search)
    output = tmp_path / "result.csv"
    args = "--ocean southern --from 2000 --to 2020 --lat-max -50 --max-id 5"

    code = cli.main(args.split() + ["-o", str(output)])

    assert code == 0
    assert output.exists()
    assert "Saved 2 measurements" in capsys.readouterr().out


def test_cli_reports_errors(tmp_path, capsys):
    code = cli.main(
        ["--ocean", "mediterranean", "-o", str(tmp_path / "x.csv")]
    )

    assert code == 1
    assert "Unknown ocean" in capsys.readouterr().err

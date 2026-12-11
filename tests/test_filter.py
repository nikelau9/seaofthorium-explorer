"""Tests for filter_data, using a small hand-made table."""

import pandas as pd

from seaofthorium_explorer.filter import filter_data
from seaofthorium_explorer.query import ThoriumQuery


def make_table():
    """Three rows: Southern Ocean 2009, Atlantic 1997, Arctic+Pacific 2015."""
    return pd.DataFrame(
        {
            "dataset_id": [1, 2, 3],
            "lat": [-64.9, 36.0, 75.0],
            "lon": [-64.4, -10.0, -160.0],
            "year": [2009, 1997, 2015],
            "ocean": [
                "southern ocean",
                "atlantic ocean",
                "arctic ocean and pacific ocean",
            ],
        }
    )


def test_no_filters_keeps_everything():
    assert len(filter_data(make_table(), ThoriumQuery())) == 3


def test_filter_by_ocean():
    result = filter_data(make_table(), ThoriumQuery(ocean="pacific"))
    assert list(result["dataset_id"]) == [3]


def test_filter_by_box_and_years():
    query = ThoriumQuery(lat_min=0, start_year=2000)
    result = filter_data(make_table(), query)
    assert list(result["dataset_id"]) == [3]

# """Tests for the ThoriumQuery class."""

import pytest

from seaofthorium_explorer.query import ThoriumQuery


def test_defaults_do_not_filter():
    q = ThoriumQuery()
    assert q.ocean is None
    assert (q.lat_min, q.lat_max, q.lon_min, q.lon_max) == (-90, 90, -180, 180)


def test_ocean_is_normalized():
    q = ThoriumQuery(ocean="  Southern ")
    assert q.ocean == "southern"


@pytest.mark.parametrize(
    "kwargs",
    [
        {"ocean": "mediterranean"},
        {"start_year": 2020, "end_year": 2000},
        {"lat_min": -100},
        {"lat_min": 50, "lat_max": 40},
        {"lon_max": 200},
        {"lon_min": 10, "lon_max": -10},
    ],
)
def test_invalid_filters_raise(kwargs):
    with pytest.raises(ValueError):
        ThoriumQuery(**kwargs)


def test_arguments_must_be_named():
    with pytest.raises(TypeError):
        ThoriumQuery("southern")


def test_repr():
    q = ThoriumQuery(ocean="southern", start_year=2000, end_year=2010)
    assert repr(q) == (
        "ThoriumQuery(ocean='southern', start_year=2000, end_year=2010, "
        "lat_min=-90, lat_max=90, lon_min=-180, lon_max=180)"
    )

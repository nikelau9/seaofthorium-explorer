"""Apply a ThoriumQuery to a table of Th-234 data."""

import pandas as pd

from seaofthorium_explorer.query import ThoriumQuery


def filter_data(df: pd.DataFrame, query: ThoriumQuery) -> pd.DataFrame:
    """Keep only the rows that match the ocean, years and lat/lon box."""
    keep = df["lat"].between(query.lat_min, query.lat_max)
    keep &= df["lon"].between(query.lon_min, query.lon_max)
    keep &= df["year"].between(query.start_year, query.end_year)
    if query.ocean is not None:
        keep &= df["ocean"].str.contains(query.ocean, na=False)
    return df[keep].reset_index(drop=True)

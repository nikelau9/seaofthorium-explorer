"""Search the Sea of Thorium repository: download, load and filter."""

import pandas as pd

from seaofthorium_explorer.download import download_many
from seaofthorium_explorer.filter import filter_data
from seaofthorium_explorer.load import load_all
from seaofthorium_explorer.query import ThoriumQuery

# Number of datasets listed on the website in December 2026
LAST_DATASET_ID = 261


def search(
    query: ThoriumQuery,
    dataset_ids=range(1, LAST_DATASET_ID + 1),
    folder: str = "data/raw",
) -> pd.DataFrame:
    """Return the Th-234 measurements that match the query."""
    paths = download_many(dataset_ids, folder)
    df = load_all(paths)
    return filter_data(df, query)

"""Download dataset files from the Sea of Thorium repository."""

import time
from pathlib import Path

import requests

BASE_URL = "https://www.seaofthorium.com/index.php/en"


class SotDownloadError(Exception):
    """Raised when a dataset cannot be downloaded from Sea of Thorium."""


def download_dataset(
    dataset_id: int,
    folder: str | Path = "data/raw",
    timeout: int = 60,
    pause: float = 1.0,
) -> Path:
    """Download one dataset file, or reuse it if it is already on disk."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"dataset_{dataset_id}.xlsx"

    if path.exists():
        return path

    url = f"{BASE_URL}/download/{dataset_id}"
    try:
        response = requests.get(url, timeout=timeout)
    except requests.RequestException as error:
        raise SotDownloadError(f"Could not connect to {url}") from error

    if response.status_code != 200:
        raise SotDownloadError(
            f"Download failed with status {response.status_code}: {url}"
        )

    path.write_bytes(response.content)
    time.sleep(pause)
    return path


def download_many(
    dataset_ids, folder: str | Path = "data/raw", pause: float = 1.0
) -> list[Path]:
    """Download several datasets, skipping the ones that fail."""
    paths = []
    for dataset_id in dataset_ids:
        try:
            paths.append(download_dataset(dataset_id, folder, pause=pause))
        except SotDownloadError as error:
            print(f"Skipping dataset {dataset_id}: {error}")
    return paths

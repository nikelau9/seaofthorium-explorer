"""Tests for the download module, without connecting to Sea of Thorium."""

import pytest
import requests

from seaofthorium_explorer.download import SotDownloadError, download_dataset


class FakeResponse:
    """Imitates the object returned by requests.get."""

    def __init__(self, status_code, content=b""):
        self.status_code = status_code
        self.content = content


def test_download_saves_bytes(tmp_path, monkeypatch):
    def fake_get(url, timeout):
        return FakeResponse(200, b"fake excel")

    monkeypatch.setattr(requests, "get", fake_get)
    path = download_dataset(1, tmp_path, pause=0)

    assert path.name == "dataset_1.xlsx"
    assert path.read_bytes() == b"fake excel"


def test_download_uses_cache(tmp_path, monkeypatch):
    (tmp_path / "dataset_1.xlsx").write_bytes(b"old file")

    def must_not_be_called(url, timeout):
        raise AssertionError("requests.get should not be called")

    monkeypatch.setattr(requests, "get", must_not_be_called)
    path = download_dataset(1, tmp_path)

    assert path.read_bytes() == b"old file"


def test_download_404_raises(tmp_path, monkeypatch):
    def fake_get(url, timeout):
        return FakeResponse(404)

    monkeypatch.setattr(requests, "get", fake_get)
    with pytest.raises(SotDownloadError):
        download_dataset(999, tmp_path, pause=0)


def test_no_connection_raises(tmp_path, monkeypatch):
    def broken_get(url, timeout):
        raise requests.ConnectionError("no network")

    monkeypatch.setattr(requests, "get", broken_get)
    with pytest.raises(SotDownloadError):
        download_dataset(1, tmp_path, pause=0)

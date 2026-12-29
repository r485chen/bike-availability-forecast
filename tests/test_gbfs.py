import gzip
import json

import pytest

from bikecast.extract.gbfs import save_station_status, station_status_url


def test_station_status_url():
    with open("tests/fixtures/gbfs.json", "r") as f:
        gbfs_response = json.load(f)
    assert (
        station_status_url(gbfs_response)
        == "https://gbfs.lyft.com/gbfs/2.3/bkn/en/station_status.json"
    )


def test_station_status_url_raises_value_error():

    gbfs_response_without_station_status = {
        "data": {
            "en": {
                "feeds": [
                    {"name": "gbfs", "url": "https://example.com/gbfs.json"},
                ]
            }
        }
    }

    with pytest.raises(ValueError):
        station_status_url(gbfs_response_without_station_status)


def test_save_station_status(tmp_path):
    data = {
        "last_updated": 1735689600,
        "data": {"stations": []},
    }

    save_station_status(data, tmp_path)

    assert (tmp_path / "station_status_1735689600.json.gz").exists()

    with gzip.open(tmp_path / "station_status_1735689600.json.gz", "rt") as f:
        assert json.load(f) == data

import json

from bikecast.extract.gbfs import station_status_url


def test_station_status_url():
    with open("tests/fixtures/gbfs.json", "r") as f:
        gbfs_response = json.load(f)
    assert station_status_url(gbfs_response) == "https://gbfs.lyft.com/gbfs/2.3/bkn/en/station_status.json"

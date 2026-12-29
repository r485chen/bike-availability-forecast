import gzip
import json
from pathlib import Path

import requests


def station_status_url(gbfs):
    """Return the station_status feed URL from a GBFS index.

    Args:
        gbfs: Parsed contents of gbfs.json.

    Returns:
        The URL of the station_status feed.

    Raises:
        ValueError: If there is no station_status feed.
    """
    feeds = gbfs["data"]["en"]["feeds"]
    for feed in feeds:
        if feed["name"] == "station_status":
            return feed["url"]
    raise ValueError("station_status feed not found")


def fetch_gbfs():
    """Download the Citi Bike GBFS feed index."""
    response = requests.get(
        "https://gbfs.citibikenyc.com/gbfs/2.3/gbfs.json",
        timeout=10,
    )
    response.raise_for_status()
    return response.json()


def fetch_station_status(url):
    """Download the station_status feed from a URL.

    Args:
        url: The URL of the station_status feed.

    Returns:
        The parsed contents of the station_status feed.

    Raises:
        requests.RequestException: If the request fails.
    """
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json()


def save_station_status(data, folder="data/raw"):
    """Save the station_status feed to a gzipped JSON file.

    The file name comes from data["last_updated"].

    Args:
        data: The parsed contents of the station_status feed.
        folder: The folder to save the file in. Defaults to data/raw.
    """
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"station_status_{data['last_updated']}.json.gz"
    with gzip.open(path, "wt") as f:
        json.dump(data, f)

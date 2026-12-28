import gzip
import json
from pathlib import Path

import requests


def station_status_url(gbfs):
    feeds = gbfs["data"]["en"]["feeds"]
    for feed in feeds:
        if feed["name"] == "station_status":
            return feed["url"]
    raise ValueError("station_status feed not found")




def fetch_gbfs():
    response = requests.get(
    "https://gbfs.citibikenyc.com/gbfs/2.3/gbfs.json",
    timeout=10,
    )
    response.raise_for_status()
    return response.json()



def fetch_station_status(url):
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json()


def save_station_status(data, filename):
    folder= Path("data/raw")
    folder.mkdir(parents=True, exist_ok=True)
    filename = folder / f"{filename}.json.gz"
    with gzip.open(filename, "wt") as f:
        json.dump(data, f)


 

    
    




import requests


def fetch_weather():
    """Fetch hourly NYC weather from Open-Meteo.

    Returns:
        Hourly temperature_2m in °C, precipitation in mm, and wind_speed_10m in km/h.
    """
    response = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": 40.7128,
            "longitude": -74.0060,
            "hourly": "temperature_2m,precipitation,wind_speed_10m",
            "past_days": 1,
            "forecast_days": 2,
            "timezone": "America/New_York",
            "timeformat": "unixtime",
        },
        timeout=10,
    )
    response.raise_for_status()
    return response.json()["hourly"]

import requests


def fetch_weather():
    """Fetch the weather data from the Open-Meteo API."""
    response = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": 40.7128,
            "longitude": -74.0060,
            "hourly": "temperature_2m,precipitation,wind_speed_10m",
            "past_days": 1,
            "forecast_days": 2,
            "timezone": "America/New_York",
        },
        timeout=10,
    )
    response.raise_for_status()
    return response.json()["hourly"]

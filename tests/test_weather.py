import json


def test_weather_fixture_has_hourly_fields():
    with open("tests/fixtures/weather.json", "r") as f:
        weather_response = json.load(f)

    hourly = weather_response["hourly"]
    assert "temperature_2m" in hourly
    assert "precipitation" in hourly
    assert "wind_speed_10m" in hourly

import json

from bikecast.extract import weather


class FakeResponse:
    def raise_for_status(self):
        pass

    def json(self):
        with open("tests/fixtures/weather.json", "r") as f:
            weather_response = json.load(f)
            return weather_response


def fake_get(*args, **kwargs):
    return FakeResponse()


def test_fetch_weather(monkeypatch):
    monkeypatch.setattr(
        "bikecast.extract.weather.requests.get",
        fake_get,
    )
    hourly = weather.fetch_weather()
    assert "time" in hourly
    assert "temperature_2m" in hourly
    assert "precipitation" in hourly
    assert "wind_speed_10m" in hourly


def test_weather_fixture_has_hourly_fields():
    with open("tests/fixtures/weather.json", "r") as f:
        weather_response = json.load(f)

    hourly = weather_response["hourly"]
    assert "temperature_2m" in hourly
    assert "precipitation" in hourly
    assert "wind_speed_10m" in hourly

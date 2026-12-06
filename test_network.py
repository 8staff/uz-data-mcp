import json
from unittest.mock import patch

import server


class FakeResponse:
    def __init__(self, payload):
        self._data = json.dumps(payload).encode("utf-8")

    def read(self):
        return self._data

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False


CURRENCY_PAYLOAD = [
    {"Ccy": "USD", "Nominal": "1", "Rate": "12000.00", "Date": "06.12.2026"}
]

PRAYER_PAYLOAD = {
    "data": {
        "timings": {
            "Fajr": "05:30",
            "Sunrise": "07:00",
            "Dhuhr": "12:15",
            "Asr": "15:20",
            "Maghrib": "17:30",
            "Isha": "19:00",
        }
    }
}


def test_currency_success():
    with patch("server.urllib.request.urlopen", return_value=FakeResponse(CURRENCY_PAYLOAD)):
        result = server.get_currency_rate("USD")
    assert "1 USD = 12000.00 UZS" in result
    assert "06.12.2026" in result


def test_currency_code_is_uppercased_in_url():
    with patch("server.urllib.request.urlopen", return_value=FakeResponse(CURRENCY_PAYLOAD)) as mock:
        server.get_currency_rate(" eur ")
    assert mock.call_args[0][0].endswith("/EUR/")


def test_currency_not_found():
    with patch("server.urllib.request.urlopen", return_value=FakeResponse([])):
        result = server.get_currency_rate("XXX")
    assert result == "Currency not found: XXX"


def test_currency_network_error():
    with patch("server.urllib.request.urlopen", side_effect=Exception("boom")):
        result = server.get_currency_rate("USD")
    assert result.startswith("Error:")


def test_prayer_times_success():
    with patch("server.urllib.request.urlopen", return_value=FakeResponse(PRAYER_PAYLOAD)):
        result = server.get_prayer_times("Tashkent", "Uzbekistan")
    assert "Fajr: 05:30" in result
    assert "Isha: 19:00" in result
    assert "Tashkent" in result


def test_prayer_times_request_parameters():
    with patch("server.urllib.request.urlopen", return_value=FakeResponse(PRAYER_PAYLOAD)) as mock:
        server.get_prayer_times("Samarkand", "Uzbekistan")
    url = mock.call_args[0][0].full_url
    assert "city=Samarkand" in url
    assert "school=1" in url


def test_prayer_times_network_error():
    with patch("server.urllib.request.urlopen", side_effect=Exception("boom")):
        result = server.get_prayer_times()
    assert result.startswith("Error:")


def test_prayer_times_bad_response():
    with patch("server.urllib.request.urlopen", return_value=FakeResponse({"oops": 1})):
        result = server.get_prayer_times()
    assert result.startswith("Error:")

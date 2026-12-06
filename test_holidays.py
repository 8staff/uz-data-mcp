import datetime

from holidays_uz import format_holidays, get_holidays


def test_holiday_count():
    holidays = get_holidays(2026)
    assert len(holidays) == 8
    assert sum(1 for h in holidays if h["non_working"]) == 7


def test_known_dates_2026():
    dates = {h["date"]: h for h in get_holidays(2026)}
    assert dates[datetime.date(2026, 9, 1)]["name_en"] == "Independence Day"
    assert dates[datetime.date(2026, 12, 8)]["name_en"] == "Constitution Day"
    assert dates[datetime.date(2026, 3, 21)]["name_uz"] == "Navro'z"


def test_defenders_day_is_working_day():
    dates = {h["date"]: h for h in get_holidays(2026)}
    assert dates[datetime.date(2026, 1, 14)]["non_working"] is False


def test_weekdays_2026():
    assert datetime.date(2026, 1, 1).strftime("%A") == "Thursday"
    assert datetime.date(2026, 9, 1).strftime("%A") == "Tuesday"


def test_format_contains_holidays():
    text = format_holidays(2026)
    assert "2026-09-01" in text
    assert "Mustaqillik kuni" in text

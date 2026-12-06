import datetime

# (month, day, Uzbek name, English name, is non-working day)
FIXED_HOLIDAYS = [
    (1, 1, "Yangi yil", "New Year's Day", True),
    (1, 14, "Vatan himoyachilari kuni", "Defenders of the Motherland Day", False),
    (3, 8, "Xalqaro xotin-qizlar kuni", "International Women's Day", True),
    (3, 21, "Navro'z", "Navruz", True),
    (5, 9, "Xotira va qadrlash kuni", "Day of Remembrance and Honor", True),
    (9, 1, "Mustaqillik kuni", "Independence Day", True),
    (10, 1, "O'qituvchi va murabbiylar kuni", "Teachers' and Mentors' Day", True),
    (12, 8, "Konstitutsiya kuni", "Constitution Day", True),
]

NOTE = (
    "Note: Ramazon hayit and Qurbon hayit dates change every year and are not included. "
    "Extra days off and weekend transfers are set by yearly presidential decree and are not included."
)


def get_holidays(year: int) -> list:
    """Return the fixed-date holidays of Uzbekistan for a year."""
    result = []
    for month, day, name_uz, name_en, non_working in FIXED_HOLIDAYS:
        result.append(
            {
                "date": datetime.date(year, month, day),
                "name_uz": name_uz,
                "name_en": name_en,
                "non_working": non_working,
            }
        )
    return result


def format_holidays(year: int) -> str:
    lines = [f"Public holidays of Uzbekistan in {year}:"]
    for h in get_holidays(year):
        status = "non-working day" if h["non_working"] else "working day"
        lines.append(
            f"{h['date'].isoformat()} ({h['date'].strftime('%A')}): "
            f"{h['name_uz']} / {h['name_en']} [{status}]"
        )
    lines.append(NOTE)
    return "\n".join(lines)

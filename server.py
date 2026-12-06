import datetime
import json
import urllib.parse
import urllib.request

from mcp.server.fastmcp import FastMCP

from holidays_uz import format_holidays
from numbers_uz import number_to_words

mcp = FastMCP("uz-data-mcp")

SINGLE = {
    "a": "а", "b": "б", "d": "д", "e": "е", "f": "ф", "g": "г",
    "h": "ҳ", "i": "и", "j": "ж", "k": "к", "l": "л", "m": "м",
    "n": "н", "o": "о", "p": "п", "q": "қ", "r": "р", "s": "с",
    "t": "т", "u": "у", "v": "в", "x": "х", "y": "й", "z": "з",
    "'": "ъ",
}

DOUBLE = {
    "o'": "ў", "g'": "ғ", "sh": "ш", "ch": "ч",
    "yo": "ё", "yu": "ю", "ya": "я", "ye": "е",
}

CYR_TO_LAT = {
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e",
    "ё": "yo", "ж": "j", "з": "z", "и": "i", "й": "y", "к": "k",
    "л": "l", "м": "m", "н": "n", "о": "o", "п": "p", "р": "r",
    "с": "s", "т": "t", "у": "u", "ф": "f", "х": "x", "ц": "s",
    "ч": "ch", "ш": "sh", "ъ": "'", "ь": "", "э": "e", "ю": "yu",
    "я": "ya", "ў": "o'", "қ": "q", "ғ": "g'", "ҳ": "h",
}

CYR_VOWELS = set("аеёиоуўэюя")


def latin_to_cyrillic(text: str) -> str:
    for a in "ʻʼ’‘`":
        text = text.replace(a, "'")
    result = []
    i = 0
    while i < len(text):
        pair = text[i:i + 2]
        if pair.lower() in DOUBLE:
            c = DOUBLE[pair.lower()]
            result.append(c.upper() if pair[0].isupper() else c)
            i += 2
            continue
        ch = text[i]
        low = ch.lower()
        if low in SINGLE:
            c = SINGLE[low]
            if low == "e" and (i == 0 or not text[i - 1].isalpha()):
                c = "э"
            result.append(c.upper() if ch.isupper() else c)
        else:
            result.append(ch)
        i += 1
    return "".join(result)


def cyrillic_to_latin(text: str) -> str:
    result = []
    for i, ch in enumerate(text):
        low = ch.lower()
        if low not in CYR_TO_LAT:
            result.append(ch)
            continue
        lat = CYR_TO_LAT[low]
        if low == "е":
            prev = text[i - 1].lower() if i > 0 else ""
            if i == 0 or not prev.isalpha() or prev in CYR_VOWELS:
                lat = "ye"
        result.append(lat.capitalize() if ch.isupper() else lat)
    return "".join(result)


@mcp.tool()
def convert_latin_to_cyrillic(text: str) -> str:
    """Convert Uzbek Latin text to Cyrillic."""
    return latin_to_cyrillic(text)


@mcp.tool()
def convert_cyrillic_to_latin(text: str) -> str:
    """Convert Uzbek Cyrillic text to Latin."""
    return cyrillic_to_latin(text)


@mcp.tool()
def convert_number_to_words(number: int) -> str:
    """Convert an integer to Uzbek words, e.g. 123 -> 'bir yuz yigirma uch'."""
    try:
        return number_to_words(number)
    except ValueError as e:
        return f"Error: {e}"


@mcp.tool()
def get_public_holidays(year: int = 0) -> str:
    """Get fixed-date public holidays of Uzbekistan for a year (0 = current year)."""
    if year == 0:
        year = datetime.date.today().year
    try:
        return format_holidays(year)
    except ValueError as e:
        return f"Error: {e}"


@mcp.tool()
def get_currency_rate(currency: str = "USD") -> str:
    """Get the official Central Bank of Uzbekistan rate for a currency (USD, EUR, RUB...) in UZS."""
    code = currency.strip().upper()
    url = f"https://cbu.uz/oz/arkhiv-kursov-valyut/json/{code}/"
    try:
        with urllib.request.urlopen(url, timeout=10) as r:
            data = json.loads(r.read().decode("utf-8"))
    except Exception as e:
        return f"Error: {e}"
    if not data:
        return f"Currency not found: {code}"
    item = data[0]
    return f"{item['Nominal']} {item['Ccy']} = {item['Rate']} UZS (date: {item['Date']})"


@mcp.tool()
def get_prayer_times(city: str = "Tashkent", country: str = "Uzbekistan") -> str:
    """Get today's prayer times (Hanafi Asr) for a city. Use English names, e.g. Tashkent, Samarkand."""
    today = datetime.date.today().strftime("%d-%m-%Y")
    query = urllib.parse.urlencode(
        {"city": city, "country": country, "method": 3, "school": 1}
    )
    url = f"https://api.aladhan.com/v1/timingsByCity/{today}?{query}"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "uz-data-mcp"})
        with urllib.request.urlopen(req, timeout=10) as r:
            data = json.loads(r.read().decode("utf-8"))
        timings = data["data"]["timings"]
    except Exception as e:
        return f"Error: {e}"
    names = ["Fajr", "Sunrise", "Dhuhr", "Asr", "Maghrib", "Isha"]
    lines = [f"{n}: {timings[n]}" for n in names]
    return f"Prayer times for {city}, {country} ({today}):\n" + "\n".join(lines)


if __name__ == "__main__":
    mcp.run()

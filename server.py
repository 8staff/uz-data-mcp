from mcp.server.fastmcp import FastMCP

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


@mcp.tool()
def convert_latin_to_cyrillic(text: str) -> str:
    """Convert Uzbek Latin text to Cyrillic."""
    return latin_to_cyrillic(text)


if __name__ == "__main__":
    mcp.run()

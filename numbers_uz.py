ONES = ["nol", "bir", "ikki", "uch", "to'rt", "besh", "olti", "yetti", "sakkiz", "to'qqiz"]
TENS = ["", "o'n", "yigirma", "o'ttiz", "qirq", "ellik", "oltmish", "yetmish", "sakson", "to'qson"]
SCALES = ["", "ming", "million", "milliard", "trillion"]


def _three_digits(n: int) -> list:
    parts = []
    hundreds, rest = divmod(n, 100)
    if hundreds:
        parts += [ONES[hundreds], "yuz"]
    tens, ones = divmod(rest, 10)
    if tens:
        parts.append(TENS[tens])
    if ones:
        parts.append(ONES[ones])
    return parts


def number_to_words(n: int) -> str:
    """Convert an integer to Uzbek words (Latin script)."""
    if n == 0:
        return "nol"
    if n < 0:
        return "minus " + number_to_words(-n)
    groups = []
    while n > 0:
        n, group = divmod(n, 1000)
        groups.append(group)
    if len(groups) > len(SCALES):
        raise ValueError("number too large")
    words = []
    for i in range(len(groups) - 1, -1, -1):
        if groups[i] == 0:
            continue
        words += _three_digits(groups[i])
        if SCALES[i]:
            words.append(SCALES[i])
    return " ".join(words)

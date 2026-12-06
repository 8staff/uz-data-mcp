from server import cyrillic_to_latin, latin_to_cyrillic


def test_latin_to_cyrillic_basic():
    assert latin_to_cyrillic("salom") == "салом"
    assert latin_to_cyrillic("shahar") == "шаҳар"
    assert latin_to_cyrillic("choy") == "чой"


def test_latin_to_cyrillic_special_letters():
    assert latin_to_cyrillic("O'zbekiston") == "Ўзбекистон"
    assert latin_to_cyrillic("g'oya") == "ғоя"
    assert latin_to_cyrillic("yosh") == "ёш"


def test_latin_to_cyrillic_word_initial_e():
    assert latin_to_cyrillic("ega") == "эга"


def test_latin_to_cyrillic_alternative_apostrophe():
    assert latin_to_cyrillic("o\u02bbzbek") == "ўзбек"


def test_cyrillic_to_latin_basic():
    assert cyrillic_to_latin("салом") == "salom"
    assert cyrillic_to_latin("шаҳар") == "shahar"
    assert cyrillic_to_latin("эга") == "ega"


def test_cyrillic_to_latin_special_letters():
    assert cyrillic_to_latin("Ўзбекистон") == "O'zbekiston"
    assert cyrillic_to_latin("ёш") == "yosh"
    assert cyrillic_to_latin("Ёш") == "Yosh"


def test_cyrillic_to_latin_word_initial_e():
    assert cyrillic_to_latin("ер") == "yer"


def test_cyrillic_to_latin_keeps_punctuation():
    assert cyrillic_to_latin("салом, дунё!") == "salom, dunyo!"

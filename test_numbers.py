from numbers_uz import number_to_words


def test_small_numbers():
    assert number_to_words(0) == "nol"
    assert number_to_words(5) == "besh"
    assert number_to_words(19) == "o'n to'qqiz"


def test_hundreds_and_thousands():
    assert number_to_words(100) == "bir yuz"
    assert number_to_words(123) == "bir yuz yigirma uch"
    assert number_to_words(1000) == "bir ming"
    assert number_to_words(2025) == "ikki ming yigirma besh"


def test_millions():
    assert number_to_words(1000000) == "bir million"
    assert number_to_words(1050300) == "bir million ellik ming uch yuz"


def test_negative():
    assert number_to_words(-5) == "minus besh"

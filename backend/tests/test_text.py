from app.text import Text

text = Text()


def test_tokens_are_stable():
    assert text.tokens("UK PM") == 2


def test_norm_removes_noise():
    assert text.norm("The Keir Starmer!") == "keir starmer"


def test_ok_aliases():
    assert text.ok("Starmer.", ["Keir Starmer", "Starmer"])


def test_ok_list_punctuation():
    assert text.ok("2,3,5,7,11", ["2 3 5 7 11"])

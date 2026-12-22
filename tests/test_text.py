from polly_canary import (
    capitalize_words,
    longest_word,
    reverse_words,
    unique_word_count,
    unique_words,
    word_count,
)


def test_counts_words():
    assert word_count("  one two\tthree\n") == 3
    assert word_count("") == 0


def test_reverses_words():
    assert reverse_words("a  b c") == "c b a"
    assert reverse_words("") == ""


def test_capitalizes_words():
    assert capitalize_words("hello  wide world") == "Hello Wide World"
    assert capitalize_words("") == ""
    assert capitalize_words(" \t\n ") == ""
    assert capitalize_words("1st place") == "1st Place"
    assert capitalize_words("ⅳ place") == "ⅳ Place"
    assert capitalize_words("  hELLo\twOrLd\na-b  ") == "HELLo WOrLd A-b"


def test_longest_word():
    assert longest_word("a quick fox") == "quick"
    assert longest_word("  a\tMiXeD\nfox  ") == "MiXeD"
    assert longest_word("four cat!!") == "cat!!"
    assert longest_word("") == ""
    assert longest_word(" \t\n ") == ""
    assert longest_word("red fox") == "red"


def test_unique_words():
    assert unique_words("The cat the dog") == ["The", "cat", "dog"]
    assert unique_words("  Zoo\tcat,\nZOO  cat CAT, cat  ") == ["Zoo", "cat,", "cat"]
    assert unique_words("Straße STRASSE straße") == ["Straße"]
    assert unique_words("") == []
    assert unique_words(" \t\n ") == []


def test_unique_word_count():
    for text, expected in [
        ("The cat the dog", 3),
        ("", 0),
        (" \t\n ", 0),
        ("Straße STRASSE straße", 1),
        ("  Zoo\tcat,\nZOO  cat CAT, cat  ", 3),
    ]:
        count = unique_word_count(text)
        assert type(count) is int
        assert count == expected
        assert count == len(unique_words(text))

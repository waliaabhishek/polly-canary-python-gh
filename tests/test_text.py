from polly_canary import capitalize_words, reverse_words, word_count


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

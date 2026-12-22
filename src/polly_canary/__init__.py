"""Small text utilities. Polly v2 canary: tickets against this package exercise the delivery path end to end."""


def word_count(text: str) -> int:
    """Count the words in text, where a word is a run of non-whitespace characters."""
    return len(text.split())


def reverse_words(text: str) -> str:
    """Return text with its words in reverse order, separated by single spaces."""
    return " ".join(reversed(text.split()))


def capitalize_words(text: str) -> str:
    """Uppercase initial letters and join words with single spaces."""
    return " ".join(
        word[0].upper() + word[1:] if word[0].isalpha() else word
        for word in text.split()
    )


def longest_word(text: str) -> str:
    """Return the first longest word, or an empty string if there are no words."""
    longest = ""
    for word in text.split():
        if len(word) > len(longest):
            longest = word
    return longest


def unique_words(text: str) -> list[str]:
    """Return distinct words in first-seen order with their original spelling."""
    first_by_key: dict[str, str] = {}
    for word in text.split():
        first_by_key.setdefault(word.casefold(), word)
    return list(first_by_key.values())


def unique_word_count(text: str) -> int:
    """Count the distinct words in text."""
    return len(unique_words(text))

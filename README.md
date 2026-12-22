# polly-canary-python-gh

A small uv-managed Python package that Polly v2 delivers tickets against, end to end. See `.polly/profile.json` for the checks.

## Functions

`word_count` returns the number of words separated by whitespace.

```python
word_count("one  two\tthree")  # 3
```

`reverse_words` returns the words in reverse order with one space between them.

```python
reverse_words("one  two three")  # "three two one"
```

`capitalize_words` returns the words joined by single spaces and uppercases only the first character of each word if it is a letter.

```python
capitalize_words("1st  place for iOS")  # "1st Place For IOS"
```

`longest_word` splits text on whitespace and returns the longest word with its original spelling and case.
Punctuation counts toward the length. If words tie, it returns the first one. If there are no words, it returns `""`.

```python
longest_word("red fox")  # "red"
```

`unique_words` splits text on whitespace and returns each distinct word once.
Punctuation stays part of the word. Words match if their `str.casefold()` results are equal.
The list keeps the order and spelling of the first occurrence of each word.

```python
unique_words("The cat the dog")  # ["The", "cat", "dog"]
```

`unique_word_count` counts the words returned by `unique_words`. If there are no words, it returns `0`.

```python
unique_word_count("The cat the dog")  # 3
```

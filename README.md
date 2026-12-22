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

# Exercises: Section 8: Dictionaries

Edit **`ex08_dictionaries.py`**. Each function has a description and examples. Replace `raise NotImplementedError` with your code, then check your work:

```sh
python -m pytest exercises/08-dictionaries -v
```

A failing test names the case that went wrong. Read it, fix one thing, run again. See [debugging](../../01-python/debugging.md) if you get stuck. A reference solution is in `solutions/`: try each exercise first.

## 1. `word_frequency(text)`

```text
Return a dict of how often each word occurs. Ignore case and split
on whitespace.

word_frequency('the cat The dog') -> {'the': 2, 'cat': 1, 'dog': 1}
```

## 2. `invert(d)`

```text
Return a dict with keys and values swapped. Assume values are unique.

invert({'a': 1, 'b': 2}) -> {1: 'a', 2: 'b'}
```

## 3. `merge_sum(d1, d2)`

```text
Return a new dict with all keys of both. If a key is in both, add
the values. Do not change the inputs.

merge_sum({'a': 1, 'b': 2}, {'b': 3, 'c': 4}) -> {'a': 1, 'b': 5, 'c': 4}
```

## 4. `group_by_length(words)`

```text
Return a dict mapping word length to the list of words of that
length, in the original order.

group_by_length(['hi', 'yo', 'cat']) -> {2: ['hi', 'yo'], 3: ['cat']}
```

## 5. `get_nested(data, keys, default=None)`

```text
Follow a list of keys into nested dicts and return the value found.
If any key is missing, return `default`.

d = {'a': {'b': {'c': 42}}}
get_nested(d, ['a', 'b', 'c']) -> 42
get_nested(d, ['a', 'x']) -> None
```

# Exercises: Section 4: Strings

Edit **`ex04_strings.py`**. Each function has a description and examples. Replace `raise NotImplementedError` with your code, then check your work:

```sh
python -m pytest exercises/04-strings -v
```

A failing test names the case that went wrong. Read it, fix one thing, run again. See [debugging](../../01-python/debugging.md) if you get stuck. A reference solution is in `solutions/`: try each exercise first.

## 1. `reverse(text)`

```text
Return the text backwards.

reverse('python') -> 'nohtyp'
```

## 2. `is_palindrome(text)`

```text
Return True if the text reads the same both ways, ignoring case
and spaces.

is_palindrome('Never odd or even') -> True
is_palindrome('python') -> False
```

## 3. `count_vowels(text)`

```text
Return how many of the letters a, e, i, o, u appear (any case).

count_vowels('Hello World') -> 3
```

## 4. `clean_name(text)`

```text
Remove extra spaces and return each word capitalised.

clean_name('  jOHN    smith ') -> 'John Smith'
```

## 5. `format_price(name, price)`

```text
Return '<name>: $<price with 2 decimals>'.

format_price('Widget', 4.5) -> 'Widget: $4.50'
```

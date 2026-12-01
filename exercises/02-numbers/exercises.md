# Exercises: Section 2: Numbers

Edit **`ex02_numbers.py`**. Each function has a description and examples. Replace `raise NotImplementedError` with your code, then check your work:

```sh
python -m pytest exercises/02-numbers -v
```

A failing test names the case that went wrong. Read it, fix one thing, run again. See [debugging](../../01-python/debugging.md) if you get stuck. A reference solution is in `solutions/`: try each exercise first.

## 1. `is_even(n)`

```text
Return True if the integer `n` is even.

is_even(4) -> True
is_even(7) -> False
```

## 2. `celsius_to_fahrenheit(c)`

```text
Convert Celsius to Fahrenheit: F = C * 9 / 5 + 32.

celsius_to_fahrenheit(100) -> 212.0
celsius_to_fahrenheit(0) -> 32.0
```

## 3. `minutes_to_hours(total_minutes)`

```text
Return `(hours, minutes)` for a number of minutes. Hint: divmod().

minutes_to_hours(135) -> (2, 15)
```

## 4. `to_binary(n)`

```text
Return the binary digits of a non-negative integer as a string,
without the '0b' prefix.

to_binary(10) -> '1010'
```

## 5. `from_binary(text)`

```text
Return the integer value of a binary string.

from_binary('1010') -> 10
```

## 6. `floats_equal(a, b, tolerance=1e-09)`

```text
Return True if two floats differ by less than `tolerance`.
Floats cannot store most decimals exactly, so 0.1 + 0.2 != 0.3.

floats_equal(0.1 + 0.2, 0.3) -> True
floats_equal(1.0, 1.1) -> False
```

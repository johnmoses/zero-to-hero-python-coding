# Exercises: Section 3: Booleans

Edit **`ex03_booleans.py`**. Each function has a description and examples. Replace `raise NotImplementedError` with your code, then check your work:

```sh
python -m pytest exercises/03-booleans -v
```

A failing test names the case that went wrong. Read it, fix one thing, run again. See [debugging](../../01-python/debugging.md) if you get stuck. A reference solution is in `solutions/`: try each exercise first.

## 1. `can_join(age, has_id)`

```text
Return True only if `age` is 18 or more AND `has_id` is True.

can_join(20, True) -> True
can_join(20, False) -> False
can_join(15, True) -> False
```

## 2. `in_range(x, low, high)`

```text
Return True if `low <= x <= high` (both ends included).
Hint: Python allows chained comparisons.

in_range(5, 1, 10) -> True
in_range(10, 1, 10) -> True
in_range(11, 1, 10) -> False
```

## 3. `count_truthy(values)`

```text
Return how many items of the list are truthy.
Falsy values: 0, 0.0, '', [], {}, (), set(), None, False.

count_truthy([0, 1, '', 'a', [], [0], None]) -> 3
```

## 4. `exactly_one(a, b)`

```text
Return True if exactly one of `a` and `b` is True (exclusive or).

exactly_one(True, False) -> True
exactly_one(True, True) -> False
exactly_one(False, False) -> False
```

## 5. `is_leap_year(year)`

```text
Return True for leap years: divisible by 4, except years divisible
by 100, unless also divisible by 400.

is_leap_year(2024) -> True
is_leap_year(1900) -> False
is_leap_year(2000) -> True
```

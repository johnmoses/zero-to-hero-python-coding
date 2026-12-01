# Exercises: Section 7: Sets

Edit **`ex07_sets.py`**. Each function has a description and examples. Replace `raise NotImplementedError` with your code, then check your work:

```sh
python -m pytest exercises/07-sets -v
```

A failing test names the case that went wrong. Read it, fix one thing, run again. See [debugging](../../01-python/debugging.md) if you get stuck. A reference solution is in `solutions/`: try each exercise first.

## 1. `unique_count(items)`

```text
Return how many different values the list holds.

unique_count([1, 2, 2, 3, 3, 3]) -> 3
```

## 2. `common_elements(a, b)`

```text
Return a sorted list of values that appear in both lists, without
duplicates.

common_elements([1, 2, 2, 3], [2, 3, 4]) -> [2, 3]
```

## 3. `only_in_first(a, b)`

```text
Return a sorted list of values in `a` that are not in `b`.

only_in_first([1, 2, 3, 4], [3, 4, 5]) -> [1, 2]
```

## 4. `has_duplicates(items)`

```text
Return True if any value appears more than once.

has_duplicates([1, 2, 3]) -> False
has_duplicates([1, 2, 1]) -> True
```

## 5. `missing_numbers(nums, n)`

```text
Return a sorted list of the numbers from 1 to `n` (inclusive) that
are not in `nums`.

missing_numbers([1, 3, 5], 6) -> [2, 4, 6]
```

# Exercises: Section 6: Tuples

Edit **`ex06_tuples.py`**. Each function has a description and examples. Replace `raise NotImplementedError` with your code, then check your work:

```sh
python -m pytest exercises/06-tuples -v
```

A failing test names the case that went wrong. Read it, fix one thing, run again. See [debugging](../../01-python/debugging.md) if you get stuck. A reference solution is in `solutions/`: try each exercise first.

## 1. `min_max(nums)`

```text
Return `(smallest, largest)` of a non-empty list as a tuple.

min_max([3, 9, 1, 7]) -> (1, 9)
```

## 2. `swap_pairs(pairs)`

```text
Return a list where each `(a, b)` tuple becomes `(b, a)`.

swap_pairs([(1, 'a'), (2, 'b')]) -> [('a', 1), ('b', 2)]
```

## 3. `first_last(names)`

```text
Given a tuple of two or more names, return `(first, last)`.
Hint: star unpacking, `first, *middle, last = names`.

first_last(('Ann', 'Marie', 'Lee')) -> ('Ann', 'Lee')
first_last(('Ann', 'Lee')) -> ('Ann', 'Lee')
```

## 4. `distance(p1, p2)`

```text
Return the straight-line distance between two (x, y) points.

distance((0, 0), (3, 4)) -> 5.0
```

## 5. `sort_by_second(pairs)`

```text
Return the list of tuples sorted by the second item of each tuple,
smallest first.

sort_by_second([('a', 3), ('b', 1), ('c', 2)])
    -> [('b', 1), ('c', 2), ('a', 3)]
```

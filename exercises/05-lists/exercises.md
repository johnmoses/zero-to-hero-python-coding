# Exercises: Section 5: Lists

Edit **`ex05_lists.py`**. Each function has a description and examples. Replace `raise NotImplementedError` with your code, then check your work:

```sh
python -m pytest exercises/05-lists -v
```

A failing test names the case that went wrong. Read it, fix one thing, run again. See [debugging](../../01-python/debugging.md) if you get stuck. A reference solution is in `solutions/`: try each exercise first.

## 1. `second_largest(nums)`

```text
Return the second largest distinct number in the list.
Assume at least two distinct values.

second_largest([4, 9, 1, 9, 7]) -> 7
```

## 2. `remove_duplicates(items)`

```text
Return a new list without duplicates, keeping the first occurrence
and the original order.

remove_duplicates([3, 1, 3, 2, 1]) -> [3, 1, 2]
```

## 3. `rotate(items, k)`

```text
Return a new list rotated to the right by `k` places.
`k` may be larger than the list length. Do not change the input list.

rotate([1, 2, 3, 4, 5], 2) -> [4, 5, 1, 2, 3]
rotate([], 3) -> []
```

## 4. `flatten(list_of_lists)`

```text
Return one list with all items of the inner lists, in order.

flatten([[1, 2], [3], [], [4, 5]]) -> [1, 2, 3, 4, 5]
```

## 5. `squares_of_evens(nums)`

```text
Return the squares of the even numbers, using a list comprehension.

squares_of_evens([1, 2, 3, 4]) -> [4, 16]
```

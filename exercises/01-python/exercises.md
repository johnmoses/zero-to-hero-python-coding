# Exercises: Section 1: Python basics, variables and memory

Edit **`ex01_python.py`**. Each function has a description and examples. Replace `raise NotImplementedError` with your code, then check your work:

```sh
python -m pytest exercises/01-python -v
```

A failing test names the case that went wrong. Read it, fix one thing, run again. See [debugging](../../01-python/debugging.md) if you get stuck. A reference solution is in `solutions/`: try each exercise first.

## 1. `greeting(name)`

```text
Return the text 'Hello, <name>!'.

greeting('Ada') -> 'Hello, Ada!'
```

## 2. `swap(a, b)`

```text
Return the two values in swapped order as `x, y`.

swap(1, 2) -> (2, 1)
```

## 3. `same_object(a, b)`

```text
Return True if `a` and `b` are the very same object in memory
(not just equal). Hint: identity, not equality.

x = [1]
same_object(x, x) -> True
same_object([1], [1]) -> False
```

## 4. `add_item(item, items=None)`

```text
Return a list containing `item` added to the end of `items`.
If `items` is None, start from a new empty list. Calling the function
twice without `items` must not share state between calls.

add_item(1) -> [1]
add_item(2) -> [2]
add_item(3, [1, 2]) -> [1, 2, 3]
```

## 5. `independent_copy(grid)`

```text
Return a copy of a list of lists such that changing the copy never
changes the original, including the inner lists.
Hint: see memory_copy.py.

g = [[1, 2], [3, 4]]
c = independent_copy(g)
c[0][0] = 99   # g[0][0] is still 1
```

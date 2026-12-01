# Exercises: Section 9: Expressions and operators

Edit **`ex09_expressions.py`**. Each function has a description and examples. Replace `raise NotImplementedError` with your code, then check your work:

```sh
python -m pytest exercises/09-expressions -v
```

A failing test names the case that went wrong. Read it, fix one thing, run again. See [debugging](../../01-python/debugging.md) if you get stuck. A reference solution is in `solutions/`: try each exercise first.

## 1. `calculate(a, op, b)`

```text
Apply the operator given as text: '+', '-', '*', '/', '//', '%', '**'.

calculate(7, '//', 2) -> 3
calculate(2, '**', 5) -> 32
calculate(7, '%', 3) -> 1
```

## 2. `discount_price(price, percent)`

```text
Return the price after a percentage discount, rounded to 2 decimals.

discount_price(80, 25) -> 60.0
discount_price(19.99, 10) -> 17.99
```

## 3. `clamp(x, low, high)`

```text
Return `x`, but not below `low` and not above `high`.

clamp(15, 0, 10) -> 10
clamp(-3, 0, 10) -> 0
clamp(5, 0, 10) -> 5
```

## 4. `get_bit(n, i)`

```text
Return bit number `i` of `n` (0 or 1). Bit 0 is the rightmost.
Hint: shift right with >> and mask with &.

get_bit(0b1010, 1) -> 1
get_bit(0b1010, 0) -> 0
```

## 5. `is_power_of_two(n)`

```text
Return True if `n` is 1, 2, 4, 8, 16, ... Hint: a power of two has
exactly one bit set, so `n & (n - 1)` is 0.

is_power_of_two(16) -> True
is_power_of_two(18) -> False
is_power_of_two(0) -> False
```

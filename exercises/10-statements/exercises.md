# Exercises: Section 10: Statements and control flow

Edit **`ex10_statements.py`**. Each function has a description and examples. Replace `raise NotImplementedError` with your code, then check your work:

```sh
python -m pytest exercises/10-statements -v
```

A failing test names the case that went wrong. Read it, fix one thing, run again. See [debugging](../../01-python/debugging.md) if you get stuck. A reference solution is in `solutions/`: try each exercise first.

## 1. `fizzbuzz(n)`

```text
Return a list for 1..n. Use 'Fizz' for multiples of 3, 'Buzz' for
multiples of 5, 'FizzBuzz' for both, otherwise the number as text.

fizzbuzz(5) -> ['1', '2', 'Fizz', '4', 'Buzz']
```

## 2. `sum_of_digits(n)`

```text
Return the sum of the digits of a non-negative integer using a
while loop (no str conversion).

sum_of_digits(1234) -> 10
sum_of_digits(0) -> 0
```

## 3. `is_prime(n)`

```text
Return True if `n` is a prime number (only divisible by 1 and itself).

is_prime(2) -> True
is_prime(15) -> False
is_prime(1) -> False
```

## 4. `collatz_steps(n)`

```text
Count the steps to reach 1: if n is even, halve it; otherwise
multiply by 3 and add 1. Start from a positive integer.

collatz_steps(1) -> 0
collatz_steps(6) -> 8     # 6,3,10,5,16,8,4,2,1
```

## 5. `first_negative_index(nums)`

```text
Return the index of the first negative number, or -1 if there is
none. Stop looping as soon as you find it (use `break` or `return`).

first_negative_index([4, 7, -2, -9]) -> 2
first_negative_index([1, 2]) -> -1
```

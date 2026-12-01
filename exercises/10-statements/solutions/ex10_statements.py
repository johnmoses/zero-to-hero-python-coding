"""Section 10: Statements and control flow"""


def fizzbuzz(n):
    """Return a list for 1..n. Use 'Fizz' for multiples of 3, 'Buzz' for
    multiples of 5, 'FizzBuzz' for both, otherwise the number as text.

    fizzbuzz(5) -> ['1', '2', 'Fizz', '4', 'Buzz']
    """
    result = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            result.append('FizzBuzz')
        elif i % 3 == 0:
            result.append('Fizz')
        elif i % 5 == 0:
            result.append('Buzz')
        else:
            result.append(str(i))
    return result


def sum_of_digits(n):
    """Return the sum of the digits of a non-negative integer using a
    while loop (no str conversion).

    sum_of_digits(1234) -> 10
    sum_of_digits(0) -> 0
    """
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total


def is_prime(n):
    """Return True if `n` is a prime number (only divisible by 1 and itself).

    is_prime(2) -> True
    is_prime(15) -> False
    is_prime(1) -> False
    """
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True


def collatz_steps(n):
    """Count the steps to reach 1: if n is even, halve it; otherwise
    multiply by 3 and add 1. Start from a positive integer.

    collatz_steps(1) -> 0
    collatz_steps(6) -> 8     # 6,3,10,5,16,8,4,2,1
    """
    steps = 0
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        steps += 1
    return steps


def first_negative_index(nums):
    """Return the index of the first negative number, or -1 if there is
    none. Stop looping as soon as you find it (use `break` or `return`).

    first_negative_index([4, 7, -2, -9]) -> 2
    first_negative_index([1, 2]) -> -1
    """
    for index, value in enumerate(nums):
        if value < 0:
            return index
    return -1

"""Section 9: Expressions and operators"""


def calculate(a, op, b):
    """Apply the operator given as text: '+', '-', '*', '/', '//', '%', '**'.

    calculate(7, '//', 2) -> 3
    calculate(2, '**', 5) -> 32
    calculate(7, '%', 3) -> 1
    """
    if op == '+':
        return a + b
    if op == '-':
        return a - b
    if op == '*':
        return a * b
    if op == '/':
        return a / b
    if op == '//':
        return a // b
    if op == '%':
        return a % b
    if op == '**':
        return a ** b
    raise ValueError(f'unknown operator: {op}')


def discount_price(price, percent):
    """Return the price after a percentage discount, rounded to 2 decimals.

    discount_price(80, 25) -> 60.0
    discount_price(19.99, 10) -> 17.99
    """
    return round(price * (1 - percent / 100), 2)


def clamp(x, low, high):
    """Return `x`, but not below `low` and not above `high`.

    clamp(15, 0, 10) -> 10
    clamp(-3, 0, 10) -> 0
    clamp(5, 0, 10) -> 5
    """
    return max(low, min(x, high))


def get_bit(n, i):
    """Return bit number `i` of `n` (0 or 1). Bit 0 is the rightmost.
    Hint: shift right with >> and mask with &.

    get_bit(0b1010, 1) -> 1
    get_bit(0b1010, 0) -> 0
    """
    return (n >> i) & 1


def is_power_of_two(n):
    """Return True if `n` is 1, 2, 4, 8, 16, ... Hint: a power of two has
    exactly one bit set, so `n & (n - 1)` is 0.

    is_power_of_two(16) -> True
    is_power_of_two(18) -> False
    is_power_of_two(0) -> False
    """
    return n > 0 and (n & (n - 1)) == 0

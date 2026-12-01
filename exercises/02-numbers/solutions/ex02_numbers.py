"""Section 2: Numbers"""


def is_even(n):
    """Return True if the integer `n` is even.

    is_even(4) -> True
    is_even(7) -> False
    """
    return n % 2 == 0


def celsius_to_fahrenheit(c):
    """Convert Celsius to Fahrenheit: F = C * 9 / 5 + 32.

    celsius_to_fahrenheit(100) -> 212.0
    celsius_to_fahrenheit(0) -> 32.0
    """
    return c * 9 / 5 + 32


def minutes_to_hours(total_minutes):
    """Return `(hours, minutes)` for a number of minutes. Hint: divmod().

    minutes_to_hours(135) -> (2, 15)
    """
    return divmod(total_minutes, 60)


def to_binary(n):
    """Return the binary digits of a non-negative integer as a string,
    without the '0b' prefix.

    to_binary(10) -> '1010'
    """
    return bin(n)[2:]


def from_binary(text):
    """Return the integer value of a binary string.

    from_binary('1010') -> 10
    """
    return int(text, 2)


def floats_equal(a, b, tolerance=1e-9):
    """Return True if two floats differ by less than `tolerance`.
    Floats cannot store most decimals exactly, so 0.1 + 0.2 != 0.3.

    floats_equal(0.1 + 0.2, 0.3) -> True
    floats_equal(1.0, 1.1) -> False
    """
    return abs(a - b) < tolerance

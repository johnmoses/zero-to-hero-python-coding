"""Section 3: Booleans"""


def can_join(age, has_id):
    """Return True only if `age` is 18 or more AND `has_id` is True.

    can_join(20, True) -> True
    can_join(20, False) -> False
    can_join(15, True) -> False
    """
    raise NotImplementedError  # replace this line with your code


def in_range(x, low, high):
    """Return True if `low <= x <= high` (both ends included).
    Hint: Python allows chained comparisons.

    in_range(5, 1, 10) -> True
    in_range(10, 1, 10) -> True
    in_range(11, 1, 10) -> False
    """
    raise NotImplementedError  # replace this line with your code


def count_truthy(values):
    """Return how many items of the list are truthy.
    Falsy values: 0, 0.0, '', [], {}, (), set(), None, False.

    count_truthy([0, 1, '', 'a', [], [0], None]) -> 3
    """
    raise NotImplementedError  # replace this line with your code


def exactly_one(a, b):
    """Return True if exactly one of `a` and `b` is True (exclusive or).

    exactly_one(True, False) -> True
    exactly_one(True, True) -> False
    exactly_one(False, False) -> False
    """
    raise NotImplementedError  # replace this line with your code


def is_leap_year(year):
    """Return True for leap years: divisible by 4, except years divisible
    by 100, unless also divisible by 400.

    is_leap_year(2024) -> True
    is_leap_year(1900) -> False
    is_leap_year(2000) -> True
    """
    raise NotImplementedError  # replace this line with your code

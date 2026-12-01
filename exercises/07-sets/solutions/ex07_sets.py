"""Section 7: Sets"""


def unique_count(items):
    """Return how many different values the list holds.

    unique_count([1, 2, 2, 3, 3, 3]) -> 3
    """
    return len(set(items))


def common_elements(a, b):
    """Return a sorted list of values that appear in both lists, without
    duplicates.

    common_elements([1, 2, 2, 3], [2, 3, 4]) -> [2, 3]
    """
    return sorted(set(a) & set(b))


def only_in_first(a, b):
    """Return a sorted list of values in `a` that are not in `b`.

    only_in_first([1, 2, 3, 4], [3, 4, 5]) -> [1, 2]
    """
    return sorted(set(a) - set(b))


def has_duplicates(items):
    """Return True if any value appears more than once.

    has_duplicates([1, 2, 3]) -> False
    has_duplicates([1, 2, 1]) -> True
    """
    return len(set(items)) != len(items)


def missing_numbers(nums, n):
    """Return a sorted list of the numbers from 1 to `n` (inclusive) that
    are not in `nums`.

    missing_numbers([1, 3, 5], 6) -> [2, 4, 6]
    """
    return sorted(set(range(1, n + 1)) - set(nums))

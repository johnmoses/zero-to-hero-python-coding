"""Section 6: Tuples"""
import math


def min_max(nums):
    """Return `(smallest, largest)` of a non-empty list as a tuple.

    min_max([3, 9, 1, 7]) -> (1, 9)
    """
    return min(nums), max(nums)


def swap_pairs(pairs):
    """Return a list where each `(a, b)` tuple becomes `(b, a)`.

    swap_pairs([(1, 'a'), (2, 'b')]) -> [('a', 1), ('b', 2)]
    """
    return [(b, a) for a, b in pairs]


def first_last(names):
    """Given a tuple of two or more names, return `(first, last)`.
    Hint: star unpacking, `first, *middle, last = names`.

    first_last(('Ann', 'Marie', 'Lee')) -> ('Ann', 'Lee')
    first_last(('Ann', 'Lee')) -> ('Ann', 'Lee')
    """
    first, *_, last = names
    return first, last


def distance(p1, p2):
    """Return the straight-line distance between two (x, y) points.

    distance((0, 0), (3, 4)) -> 5.0
    """
    return math.sqrt((p2[0] - p1[0]) ** 2 + (p2[1] - p1[1]) ** 2)


def sort_by_second(pairs):
    """Return the list of tuples sorted by the second item of each tuple,
    smallest first.

    sort_by_second([('a', 3), ('b', 1), ('c', 2)])
        -> [('b', 1), ('c', 2), ('a', 3)]
    """
    return sorted(pairs, key=lambda pair: pair[1])

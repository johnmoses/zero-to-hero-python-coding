"""Section 5: Lists"""


def second_largest(nums):
    """Return the second largest distinct number in the list.
    Assume at least two distinct values.

    second_largest([4, 9, 1, 9, 7]) -> 7
    """
    return sorted(set(nums))[-2]


def remove_duplicates(items):
    """Return a new list without duplicates, keeping the first occurrence
    and the original order.

    remove_duplicates([3, 1, 3, 2, 1]) -> [3, 1, 2]
    """
    result = []
    for item in items:
        if item not in result:
            result.append(item)
    return result


def rotate(items, k):
    """Return a new list rotated to the right by `k` places.
    `k` may be larger than the list length. Do not change the input list.

    rotate([1, 2, 3, 4, 5], 2) -> [4, 5, 1, 2, 3]
    rotate([], 3) -> []
    """
    if not items:
        return []
    k = k % len(items)
    return items[-k:] + items[:-k] if k else items[:]


def flatten(list_of_lists):
    """Return one list with all items of the inner lists, in order.

    flatten([[1, 2], [3], [], [4, 5]]) -> [1, 2, 3, 4, 5]
    """
    return [x for inner in list_of_lists for x in inner]


def squares_of_evens(nums):
    """Return the squares of the even numbers, using a list comprehension.

    squares_of_evens([1, 2, 3, 4]) -> [4, 16]
    """
    return [n * n for n in nums if n % 2 == 0]

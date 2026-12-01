"""Section 1: Python basics, variables and memory"""


def greeting(name):
    """Return the text 'Hello, <name>!'.

    greeting('Ada') -> 'Hello, Ada!'
    """
    raise NotImplementedError  # replace this line with your code


def swap(a, b):
    """Return the two values in swapped order as `x, y`.

    swap(1, 2) -> (2, 1)
    """
    raise NotImplementedError  # replace this line with your code


def same_object(a, b):
    """Return True if `a` and `b` are the very same object in memory
    (not just equal). Hint: identity, not equality.

    x = [1]
    same_object(x, x) -> True
    same_object([1], [1]) -> False
    """
    raise NotImplementedError  # replace this line with your code


def add_item(item, items=None):
    """Return a list containing `item` added to the end of `items`.
    If `items` is None, start from a new empty list. Calling the function
    twice without `items` must not share state between calls.

    add_item(1) -> [1]
    add_item(2) -> [2]
    add_item(3, [1, 2]) -> [1, 2, 3]
    """
    raise NotImplementedError  # replace this line with your code


def independent_copy(grid):
    """Return a copy of a list of lists such that changing the copy never
    changes the original, including the inner lists.
    Hint: see memory_copy.py.

    g = [[1, 2], [3, 4]]
    c = independent_copy(g)
    c[0][0] = 99   # g[0][0] is still 1
    """
    raise NotImplementedError  # replace this line with your code

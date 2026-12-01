from ex05_lists import second_largest, remove_duplicates, rotate, flatten, squares_of_evens


def test_second_largest():
    assert second_largest([4, 9, 1, 9, 7]) == 7
    assert second_largest([1, 2]) == 1
    assert second_largest([-1, -5, -3]) == -3


def test_second_largest_keeps_input():
    nums = [3, 1, 2]
    second_largest(nums)
    assert nums == [3, 1, 2]


def test_remove_duplicates():
    assert remove_duplicates([3, 1, 3, 2, 1]) == [3, 1, 2]
    assert remove_duplicates([]) == []
    assert remove_duplicates(['b', 'a', 'b']) == ['b', 'a']


def test_rotate():
    assert rotate([1, 2, 3, 4, 5], 2) == [4, 5, 1, 2, 3]
    assert rotate([1, 2, 3], 0) == [1, 2, 3]
    assert rotate([1, 2, 3], 3) == [1, 2, 3]
    assert rotate([1, 2, 3], 4) == [3, 1, 2]
    assert rotate([], 3) == []


def test_rotate_does_not_change_input():
    items = [1, 2, 3]
    result = rotate(items, 1)
    assert items == [1, 2, 3]
    assert result is not items
    assert rotate(items, 0) is not items


def test_flatten():
    assert flatten([[1, 2], [3], [], [4, 5]]) == [1, 2, 3, 4, 5]
    assert flatten([]) == []


def test_squares_of_evens():
    assert squares_of_evens([1, 2, 3, 4]) == [4, 16]
    assert squares_of_evens([1, 3]) == []
    assert squares_of_evens([0, -2]) == [0, 4]

from ex07_sets import (unique_count, common_elements, only_in_first,
                       has_duplicates, missing_numbers)


def test_unique_count():
    assert unique_count([1, 2, 2, 3, 3, 3]) == 3
    assert unique_count([]) == 0
    assert unique_count('hello') == 4


def test_common_elements():
    assert common_elements([1, 2, 2, 3], [2, 3, 4]) == [2, 3]
    assert common_elements([1], [2]) == []
    assert common_elements([3, 1, 2], [2, 1, 3]) == [1, 2, 3]


def test_only_in_first():
    assert only_in_first([1, 2, 3, 4], [3, 4, 5]) == [1, 2]
    assert only_in_first([1, 1, 2], [1]) == [2]
    assert only_in_first([], [1]) == []


def test_has_duplicates():
    assert has_duplicates([1, 2, 3]) is False
    assert has_duplicates([1, 2, 1]) is True
    assert has_duplicates([]) is False


def test_missing_numbers():
    assert missing_numbers([1, 3, 5], 6) == [2, 4, 6]
    assert missing_numbers([1, 2, 3], 3) == []
    assert missing_numbers([], 3) == [1, 2, 3]

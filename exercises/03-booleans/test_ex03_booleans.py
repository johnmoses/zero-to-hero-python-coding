import pytest
from ex03_booleans import can_join, in_range, count_truthy, exactly_one, is_leap_year


@pytest.mark.parametrize('age, has_id, expected', [
    (20, True, True), (20, False, False), (15, True, False), (18, True, True), (17, False, False)])
def test_can_join(age, has_id, expected):
    assert can_join(age, has_id) is expected


@pytest.mark.parametrize('x, expected', [(5, True), (1, True), (10, True), (0, False), (11, False)])
def test_in_range(x, expected):
    assert in_range(x, 1, 10) is expected


def test_count_truthy():
    assert count_truthy([0, 1, '', 'a', [], [0], None]) == 3
    assert count_truthy([]) == 0
    assert count_truthy([False, 0.0, {}, ()]) == 0
    assert count_truthy([True, ' ', -1]) == 3


@pytest.mark.parametrize('a, b, expected', [
    (True, False, True), (False, True, True), (True, True, False), (False, False, False)])
def test_exactly_one(a, b, expected):
    assert exactly_one(a, b) is expected


@pytest.mark.parametrize('year, expected', [
    (2024, True), (2023, False), (1900, False), (2000, True), (2100, False), (1996, True)])
def test_is_leap_year(year, expected):
    assert is_leap_year(year) is expected

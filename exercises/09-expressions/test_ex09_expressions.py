import pytest
from ex09_expressions import calculate, discount_price, clamp, get_bit, is_power_of_two


@pytest.mark.parametrize('a, op, b, expected', [
    (2, '+', 3, 5), (2, '-', 3, -1), (2, '*', 3, 6), (7, '/', 2, 3.5),
    (7, '//', 2, 3), (7, '%', 3, 1), (2, '**', 5, 32), (-7, '//', 2, -4)])
def test_calculate(a, op, b, expected):
    assert calculate(a, op, b) == expected


def test_calculate_unknown_operator():
    with pytest.raises(ValueError):
        calculate(1, '&&', 2)


def test_discount_price():
    assert discount_price(80, 25) == 60.0
    assert discount_price(19.99, 10) == 17.99
    assert discount_price(50, 0) == 50
    assert discount_price(50, 100) == 0


@pytest.mark.parametrize('x, expected', [(15, 10), (-3, 0), (5, 5), (0, 0), (10, 10)])
def test_clamp(x, expected):
    assert clamp(x, 0, 10) == expected


def test_get_bit():
    assert get_bit(0b1010, 0) == 0
    assert get_bit(0b1010, 1) == 1
    assert get_bit(0b1010, 3) == 1
    assert get_bit(0b1010, 7) == 0


@pytest.mark.parametrize('n, expected', [
    (1, True), (2, True), (16, True), (1024, True), (0, False), (3, False), (18, False), (-8, False)])
def test_is_power_of_two(n, expected):
    assert is_power_of_two(n) is expected

import pytest
from ex02_numbers import (is_even, celsius_to_fahrenheit, minutes_to_hours,
                          to_binary, from_binary, floats_equal)


@pytest.mark.parametrize('n, expected', [(4, True), (7, False), (0, True), (-3, False), (-2, True)])
def test_is_even(n, expected):
    assert is_even(n) is expected


def test_celsius_to_fahrenheit():
    assert celsius_to_fahrenheit(100) == 212
    assert celsius_to_fahrenheit(0) == 32
    assert celsius_to_fahrenheit(-40) == -40


def test_minutes_to_hours():
    assert minutes_to_hours(135) == (2, 15)
    assert minutes_to_hours(59) == (0, 59)
    assert minutes_to_hours(120) == (2, 0)


@pytest.mark.parametrize('n, text', [(0, '0'), (1, '1'), (10, '1010'), (255, '11111111')])
def test_to_binary(n, text):
    assert to_binary(n) == text


@pytest.mark.parametrize('n, text', [(0, '0'), (10, '1010'), (255, '11111111')])
def test_from_binary(n, text):
    assert from_binary(text) == n


def test_floats_equal():
    assert 0.1 + 0.2 != 0.3          # why this function exists
    assert floats_equal(0.1 + 0.2, 0.3) is True
    assert floats_equal(1.0, 1.1) is False
    assert floats_equal(1.0, 1.05, tolerance=0.1) is True

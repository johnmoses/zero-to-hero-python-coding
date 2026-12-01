import pytest
from ex10_statements import (fizzbuzz, sum_of_digits, is_prime,
                             collatz_steps, first_negative_index)


def test_fizzbuzz():
    assert fizzbuzz(5) == ['1', '2', 'Fizz', '4', 'Buzz']
    assert fizzbuzz(0) == []
    result = fizzbuzz(15)
    assert result[14] == 'FizzBuzz'
    assert result[2] == 'Fizz' and result[9] == 'Buzz'
    assert len(result) == 15


@pytest.mark.parametrize('n, expected', [(0, 0), (5, 5), (1234, 10), (999, 27), (1000, 1)])
def test_sum_of_digits(n, expected):
    assert sum_of_digits(n) == expected


@pytest.mark.parametrize('n, expected', [
    (-7, False), (0, False), (1, False), (2, True), (3, True), (4, False),
    (15, False), (17, True), (25, False), (97, True)])
def test_is_prime(n, expected):
    assert is_prime(n) is expected


@pytest.mark.parametrize('n, expected', [(1, 0), (2, 1), (6, 8), (27, 111)])
def test_collatz_steps(n, expected):
    assert collatz_steps(n) == expected


def test_first_negative_index():
    assert first_negative_index([4, 7, -2, -9]) == 2
    assert first_negative_index([1, 2]) == -1
    assert first_negative_index([]) == -1
    assert first_negative_index([-1]) == 0

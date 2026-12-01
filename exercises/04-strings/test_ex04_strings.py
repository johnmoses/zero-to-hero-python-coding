import pytest
from ex04_strings import reverse, is_palindrome, count_vowels, clean_name, format_price


def test_reverse():
    assert reverse('python') == 'nohtyp'
    assert reverse('') == ''
    assert reverse('a') == 'a'


@pytest.mark.parametrize('text, expected', [
    ('Never odd or even', True), ('python', False), ('', True), ('A man a plan a canal Panama', True), ('ab', False)])
def test_is_palindrome(text, expected):
    assert is_palindrome(text) is expected


@pytest.mark.parametrize('text, expected', [('Hello World', 3), ('', 0), ('rhythm', 0), ('AEIOU', 5)])
def test_count_vowels(text, expected):
    assert count_vowels(text) == expected


def test_clean_name():
    assert clean_name('  jOHN    smith ') == 'John Smith'
    assert clean_name('ada') == 'Ada'
    assert clean_name('') == ''


def test_format_price():
    assert format_price('Widget', 4.5) == 'Widget: $4.50'
    assert format_price('Pen', 2) == 'Pen: $2.00'
    assert format_price('Gold', 1234.567) == 'Gold: $1234.57'

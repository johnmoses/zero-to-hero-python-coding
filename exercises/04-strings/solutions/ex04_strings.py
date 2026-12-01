"""Section 4: Strings"""


def reverse(text):
    """Return the text backwards.

    reverse('python') -> 'nohtyp'
    """
    return text[::-1]


def is_palindrome(text):
    """Return True if the text reads the same both ways, ignoring case
    and spaces.

    is_palindrome('Never odd or even') -> True
    is_palindrome('python') -> False
    """
    cleaned = text.replace(' ', '').lower()
    return cleaned == cleaned[::-1]


def count_vowels(text):
    """Return how many of the letters a, e, i, o, u appear (any case).

    count_vowels('Hello World') -> 3
    """
    return sum(1 for ch in text.lower() if ch in 'aeiou')


def clean_name(text):
    """Remove extra spaces and return each word capitalised.

    clean_name('  jOHN    smith ') -> 'John Smith'
    """
    return ' '.join(text.split()).title()


def format_price(name, price):
    """Return '<name>: $<price with 2 decimals>'.

    format_price('Widget', 4.5) -> 'Widget: $4.50'
    """
    return f'{name}: ${price:.2f}'

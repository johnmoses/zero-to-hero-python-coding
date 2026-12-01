"""Section 8: Dictionaries"""


def word_frequency(text):
    """Return a dict of how often each word occurs. Ignore case and split
    on whitespace.

    word_frequency('the cat The dog') -> {'the': 2, 'cat': 1, 'dog': 1}
    """
    counts = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts


def invert(d):
    """Return a dict with keys and values swapped. Assume values are unique.

    invert({'a': 1, 'b': 2}) -> {1: 'a', 2: 'b'}
    """
    return {value: key for key, value in d.items()}


def merge_sum(d1, d2):
    """Return a new dict with all keys of both. If a key is in both, add
    the values. Do not change the inputs.

    merge_sum({'a': 1, 'b': 2}, {'b': 3, 'c': 4}) -> {'a': 1, 'b': 5, 'c': 4}
    """
    result = dict(d1)
    for key, value in d2.items():
        result[key] = result.get(key, 0) + value
    return result


def group_by_length(words):
    """Return a dict mapping word length to the list of words of that
    length, in the original order.

    group_by_length(['hi', 'yo', 'cat']) -> {2: ['hi', 'yo'], 3: ['cat']}
    """
    groups = {}
    for word in words:
        groups.setdefault(len(word), []).append(word)
    return groups


def get_nested(data, keys, default=None):
    """Follow a list of keys into nested dicts and return the value found.
    If any key is missing, return `default`.

    d = {'a': {'b': {'c': 42}}}
    get_nested(d, ['a', 'b', 'c']) -> 42
    get_nested(d, ['a', 'x']) -> None
    """
    current = data
    for key in keys:
        if not isinstance(current, dict) or key not in current:
            return default
        current = current[key]
    return current

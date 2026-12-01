from ex08_dictionaries import (word_frequency, invert, merge_sum,
                               group_by_length, get_nested)


def test_word_frequency():
    assert word_frequency('the cat The dog') == {'the': 2, 'cat': 1, 'dog': 1}
    assert word_frequency('') == {}
    assert word_frequency('  a   a ') == {'a': 2}


def test_invert():
    assert invert({'a': 1, 'b': 2}) == {1: 'a', 2: 'b'}
    assert invert({}) == {}


def test_merge_sum():
    assert merge_sum({'a': 1, 'b': 2}, {'b': 3, 'c': 4}) == {'a': 1, 'b': 5, 'c': 4}


def test_merge_sum_does_not_change_inputs():
    d1, d2 = {'a': 1}, {'a': 2}
    merge_sum(d1, d2)
    assert d1 == {'a': 1}
    assert d2 == {'a': 2}


def test_group_by_length():
    assert group_by_length(['hi', 'yo', 'cat']) == {2: ['hi', 'yo'], 3: ['cat']}
    assert group_by_length([]) == {}


def test_get_nested():
    d = {'a': {'b': {'c': 42}}}
    assert get_nested(d, ['a', 'b', 'c']) == 42
    assert get_nested(d, ['a', 'x']) is None
    assert get_nested(d, ['a', 'x'], default='none') == 'none'
    assert get_nested(d, ['a', 'b', 'c', 'd']) is None
    assert get_nested(d, []) == d
    assert get_nested({'a': 0}, ['a'], default=5) == 0

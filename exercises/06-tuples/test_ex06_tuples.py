from ex06_tuples import min_max, swap_pairs, first_last, distance, sort_by_second


def test_min_max():
    result = min_max([3, 9, 1, 7])
    assert result == (1, 9)
    assert isinstance(result, tuple)
    assert min_max([5]) == (5, 5)


def test_swap_pairs():
    assert swap_pairs([(1, 'a'), (2, 'b')]) == [('a', 1), ('b', 2)]
    assert swap_pairs([]) == []


def test_first_last():
    assert first_last(('Ann', 'Marie', 'Lee')) == ('Ann', 'Lee')
    assert first_last(('Ann', 'Lee')) == ('Ann', 'Lee')
    assert first_last(('A', 'B', 'C', 'D')) == ('A', 'D')


def test_distance():
    assert distance((0, 0), (3, 4)) == 5.0
    assert distance((1, 1), (1, 1)) == 0
    assert abs(distance((0, 0), (1, 1)) - 2 ** 0.5) < 1e-9


def test_sort_by_second():
    assert sort_by_second([('a', 3), ('b', 1), ('c', 2)]) == [('b', 1), ('c', 2), ('a', 3)]
    assert sort_by_second([]) == []

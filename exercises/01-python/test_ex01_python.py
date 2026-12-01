from ex01_python import greeting, swap, same_object, add_item, independent_copy


def test_greeting():
    assert greeting('Ada') == 'Hello, Ada!'
    assert greeting('') == 'Hello, !'


def test_swap():
    assert swap(1, 2) == (2, 1)
    assert swap('a', [1]) == ([1], 'a')


def test_same_object():
    x = [1]
    assert same_object(x, x) is True
    assert same_object([1], [1]) is False
    y = x
    assert same_object(x, y) is True


def test_add_item():
    assert add_item(3, [1, 2]) == [1, 2, 3]


def test_add_item_does_not_share_state():
    assert add_item(1) == [1]
    assert add_item(2) == [2]


def test_independent_copy():
    g = [[1, 2], [3, 4]]
    c = independent_copy(g)
    assert c == g
    c[0][0] = 99
    assert g[0][0] == 1
    c.append([5])
    assert len(g) == 2

import pytest

from primer import get_size, square, subtract


@pytest.mark.parametrize('n', [2, 5, -3])
def test_square(n):
    expected_results = {2: 4, 5: 25, -3: 9}
    assert square(n) == expected_results[n]


@pytest.mark.parametrize(
    'a, b, expected',
    [
        (10, 5, 5),
        (5, 10, -5),
        (0, 0, 0),
    ],
)
def test_subtraction(a, b, expected):
    assert subtract(a, b) == expected


def is_palindrome(word):
    return word.lower() == word.lower()[::-1]


@pytest.mark.parametrize(
    'word, expected',
    [
        ('level', True),
        ('stepik', False),
        ('Noon', True),
    ],
)
def test_is_palindrome(word, expected):
    assert is_palindrome(word) == expected


@pytest.mark.parametrize(
    'item, expected',
    [
        ('pytest', 6),
        ([1, 2, 3, 4], 4),
        ((), 0),
    ],
)
def test_get_size(item, expected):
    assert get_size(item) == expected


#пример. В этой задаче нема исодных данных
@pytest.mark.parametrize(
    'number, expected',
    [
        pytest.param(2, 4, id='positive'),
        pytest.param(-3, 9, id='negative'),
        pytest.param(0, 0, id='zero'),
    ],
)
def test_square_with_ids(number, expected):
    assert square(number) == expected

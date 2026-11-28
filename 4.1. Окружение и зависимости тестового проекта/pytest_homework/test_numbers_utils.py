from numbers_utils import is_even


def test_positive_even():
    assert is_even(4) is True


def test_positive_odd():
    assert is_even(7) is False


def test_zero():
    assert is_even(0) is True


def test_two():
    assert is_even(2) is True


from number_utils import is_negative
from text_utils import reverse_string, to_lowercase


def test_example():
    pass


def test_addition():
    assert 5 + 5 == 10


def test_string_conversion():
    assert to_lowercase('PyTest Is Awesome!') == 'pytest is awesome!'


def test_find_the_bug():
    assert is_negative(-10) is True


def test_string_reversal():
    assert reverse_string('hello') == 'olleh'


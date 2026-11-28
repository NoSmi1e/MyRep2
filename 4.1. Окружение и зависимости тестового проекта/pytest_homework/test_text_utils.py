from text_utils import is_palindrome


def test_lowercase_palindrome():
    assert is_palindrome('топот') is True


def test_mixed_case_palindrome():
    assert is_palindrome('Топот') is True


def test_not_palindrome():
    assert is_palindrome('python') is False


def test_single_character():
    assert is_palindrome('А') is True


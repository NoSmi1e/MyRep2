import pytest

from primer import divide, get_user_by_id, set_new_password


def test_division_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)


def test_user_not_found():
    with pytest.raises(ValueError):
        get_user_by_id(999)


def test_user_found_successfully():
    get_user_by_id(1)


def test_password_too_short_message():
    with pytest.raises(ValueError) as excinfo:
        set_new_password('1234567')

    assert 'Пароль слишком короткий' in str(excinfo.value)


def test_pop_from_empty_list():
    empty_list = []

    with pytest.raises(IndexError):
        empty_list.pop()

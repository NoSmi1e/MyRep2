import pytest

from primer import app_config


def get_initial_data():
    return {
        'id': 1,
        'items': ['book', 'pen'],
    }


@pytest.fixture
def user_account():
    return {
        'name': 'test_user',
        'balance': 100,
    }


def test_debug_mode_is_disabled(app_config):
    assert app_config['debug'] is False


@pytest.fixture
def product_item():
    return {
        'name': 'Laptop',
        'price': 1500,
        'in_stock': True,
    }


def test_product_in_stock(product_item):
    assert product_item['in_stock'] is True


@pytest.fixture
def sample_order():
    return {
        'order_id': 42,
        'amount': 99.90,
        'currency': 'USD',
    }


def test_order_id(sample_order):
    assert sample_order['order_id'] == 42


def test_order_currency(sample_order):
    assert sample_order['currency'] == 'USD'

import pytest


call_log = []


@pytest.fixture
def transaction_data():
    call_log.append(1)
    return {'id': 123}


def test_one(transaction_data):
    assert transaction_data['id'] == 123


def test_two(transaction_data):
    assert transaction_data['id'] == 123


@pytest.fixture(scope='session')
def db_connection():
    call_log.append(1)
    return 'connection_string'


def test_users(db_connection):
    assert db_connection == 'connection_string'


def test_products(db_connection):
    assert db_connection == 'connection_string'


@pytest.fixture(scope='module')
def config_data():
    return {'env': 'test'}


class TestAPI:
    @pytest.fixture(scope='class')
    def api_client(self):
        return 'live_client'


@pytest.fixture(scope='function')
def shopping_cart():
    return []


def test_add_item(shopping_cart):
    shopping_cart.append('apple')
    assert 'apple' in shopping_cart


def test_cart_is_initially_empty(shopping_cart):
    assert len(shopping_cart) == 0

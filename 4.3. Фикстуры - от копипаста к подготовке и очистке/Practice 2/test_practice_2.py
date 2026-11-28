import pytest

from primer import Order, Player, http_headers


@pytest.fixture
def default_user_data():
    return {
        'username': 'guest',
        'is_active': False,
    }


def test_content_type_header(http_headers):
    assert http_headers['Content-Type'] == 'application/json'


@pytest.fixture
def new_player():
    return Player('Gandalf', 99)


@pytest.fixture
def order_with_items():
    order = Order()
    order.add_item('sword')
    order.add_item('shield')
    return order


@pytest.fixture
def api_response():
    return {
        'status_code': 200,
        'data': 'Success',
    }


def test_api_status_code(api_response):
    assert api_response['status_code'] == 200

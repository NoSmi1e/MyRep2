from copy import deepcopy

import pytest

from booking_client import BookingClient


@pytest.fixture
def booking_data():
    return {
        'firstname': 'Timur',
        'lastname': 'Karimov',
        'totalprice': 420,
        'depositpaid': True,
        'bookingdates': {'checkin': '2027-08-10', 'checkout': '2027-08-15'},
        'additionalneeds': 'Breakfast',
    }


@pytest.fixture
def client():
    client = BookingClient()
    try:
        auth_response = client.authenticate()
        assert auth_response.status_code == 200, auth_response.text
        yield client
    finally:
        client.close()


@pytest.fixture(scope='function')
def booking(client, booking_data):
    response = client.create_booking(booking_data)
    response.raise_for_status()
    result = response.json()
    booking_id = result['bookingid']
    record = {
        'id': booking_id,
        'original': deepcopy(booking_data),
        'create_response': response,
        'deleted': False,
    }
    try:
        yield record
    finally:
        if not record['deleted']:
            cleanup = client.delete_booking(booking_id)
            assert cleanup.status_code == 201, (
                f'Не удалось удалить бронирование {booking_id}: '
                f'{cleanup.status_code} {cleanup.text}'
            )

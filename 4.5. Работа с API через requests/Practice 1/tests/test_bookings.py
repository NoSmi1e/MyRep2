from copy import deepcopy

import pytest
import requests


BASE_URL = 'https://restful-booker.herokuapp.com'
TIMEOUT = 15


def test_get_booking_list():
    response = requests.get(
        f'{BASE_URL}/booking', headers={'Accept': 'application/json'}, timeout=TIMEOUT
    )
    assert response.status_code == 200, response.text
    bookings = response.json()
    assert isinstance(bookings, list)
    for item in bookings:
        assert isinstance(item, dict)
        assert 'bookingid' in item
        assert type(item['bookingid']) is int


def test_create_and_read_booking(client, booking):
    response = booking['create_response']
    assert response.status_code == 200, response.text
    created = response.json()
    assert type(created['bookingid']) is int
    assert created['booking'] == booking['original']

    response = client.get_booking(booking['id'])
    assert response.status_code == 200, response.text
    assert response.json() == booking['original']


def test_partial_update_preserves_other_fields(client, booking):
    changes = {'firstname': 'Alex', 'totalprice': 600}
    expected = deepcopy(booking['original'])
    expected.update(changes)

    response = client.partial_update_booking(booking['id'], changes)
    assert response.status_code == 200, response.text
    assert response.json() == expected

    response = client.get_booking(booking['id'])
    assert response.status_code == 200, response.text
    assert response.json() == expected


def test_patch_without_authorization(client, booking):
    with requests.Session() as anonymous_session:
        anonymous_session.trust_env = False
        response = anonymous_session.patch(
            f"{BASE_URL}/booking/{booking['id']}",
            json={'firstname': 'Unauthorized'},
            headers={'Accept': 'application/json'},
            timeout=TIMEOUT,
        )
    assert response.status_code == 403, response.text

    response = client.get_booking(booking['id'])
    assert response.status_code == 200, response.text
    assert response.json() == booking['original']


def test_full_update(client, booking):
    replacement = {
        'firstname': 'Olga',
        'lastname': 'Smirnova',
        'totalprice': 900,
        'depositpaid': False,
        'bookingdates': {'checkin': '2027-09-01', 'checkout': '2027-09-07'},
        'additionalneeds': 'Dinner',
    }
    response = client.update_booking(booking['id'], replacement)
    assert response.status_code == 200, response.text
    assert response.json() == replacement

    response = client.get_booking(booking['id'])
    assert response.status_code == 200, response.text
    assert response.json() == replacement


def test_delete_booking(client, booking):
    response = client.delete_booking(booking['id'])
    if response.status_code == 201:
        booking['deleted'] = True
    assert response.status_code == 201, response.text

    response = client.get_booking(booking['id'])
    assert response.status_code == 404, response.text


@pytest.mark.parametrize(
    'changes',
    [
        pytest.param({'firstname': 'Maria'}, id='firstname'),
        pytest.param({'totalprice': 777}, id='totalprice'),
        pytest.param({'depositpaid': False}, id='depositpaid'),
    ],
)
def test_partial_update_for_each_field(client, booking, changes):
    expected = deepcopy(booking['original'])
    expected.update(changes)

    response = client.partial_update_booking(booking['id'], changes)
    assert response.status_code == 200, response.text
    assert response.json() == expected

    response = client.get_booking(booking['id'])
    assert response.status_code == 200, response.text
    assert response.json() == expected

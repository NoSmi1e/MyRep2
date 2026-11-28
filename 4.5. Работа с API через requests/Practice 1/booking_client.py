import requests


class BookingClient:
    def __init__(self, base_url='https://restful-booker.herokuapp.com', timeout=15):
        self.base_url = base_url.rstrip('/')
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({'Accept': 'application/json'})

    def authenticate(self):
        response = self.session.post(
            f'{self.base_url}/auth',
            json={'username': 'admin', 'password': 'password123'},
            timeout=self.timeout,
        )
        response.raise_for_status()
        token = response.json().get('token')
        if not token:
            raise RuntimeError('API не вернул токен авторизации')
        self.session.cookies.set('token', token)
        return response

    def create_booking(self, data):
        return self.session.post(f'{self.base_url}/booking', json=data, timeout=self.timeout)

    def get_booking(self, booking_id):
        return self.session.get(f'{self.base_url}/booking/{booking_id}', timeout=self.timeout)

    def update_booking(self, booking_id, data):
        return self.session.put(
            f'{self.base_url}/booking/{booking_id}', json=data, timeout=self.timeout
        )

    def partial_update_booking(self, booking_id, data):
        return self.session.patch(
            f'{self.base_url}/booking/{booking_id}', json=data, timeout=self.timeout
        )

    def delete_booking(self, booking_id):
        return self.session.delete(f'{self.base_url}/booking/{booking_id}', timeout=self.timeout)

    def close(self):
        self.session.close()

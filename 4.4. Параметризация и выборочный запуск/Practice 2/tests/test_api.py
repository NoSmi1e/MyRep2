def test_api_request(auth_token):
    assert auth_token == 'SECRET_TOKEN_123'


def test_api_uses_db_config(db_config):
    assert db_config['host'] == 'localhost'

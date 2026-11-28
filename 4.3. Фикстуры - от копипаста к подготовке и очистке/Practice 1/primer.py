#Пример скрытой фикстуры

import pytest


@pytest.fixture
def app_config():
    return {'url': 'http://test.com', 'debug': False}

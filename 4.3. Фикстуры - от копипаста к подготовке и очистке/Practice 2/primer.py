#примеры скрытой фикстуры и классов

import pytest


@pytest.fixture
def http_headers():
    return {'Content-Type': 'application/json'}


class Player:
    def __init__(self, name, level):
        self.name = name
        self.level = level


class Order:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

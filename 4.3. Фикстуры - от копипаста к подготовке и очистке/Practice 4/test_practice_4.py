import os

import pytest


event_log = []
SHARED_CACHE = {}
SESSIONS = []


@pytest.fixture
def event_tracker():
    event_log.append('SETUP')
    yield 'test_running'
    event_log.append('TEARDOWN')


def test_event_tracker(event_tracker):
    assert event_tracker == 'test_running'
    assert event_log[-1] == 'SETUP'


@pytest.fixture
def temp_note():
    file_path = 'note.txt'
    with open(file_path, 'x', encoding='utf-8') as file:
        file.write('My test note')

    yield file_path

    os.remove(file_path)


def test_temp_note(temp_note):
    with open(temp_note, encoding='utf-8') as file:
        assert file.read() == 'My test note'


@pytest.fixture
def clean_cache():
    yield
    SHARED_CACHE.clear()


def test_clean_cache(clean_cache):
    SHARED_CACHE['example'] = 'value'
    assert SHARED_CACHE['example'] == 'value'


@pytest.fixture(scope='session')
def test_database():
    yield {'status': 'connected'}
    print('Closing database connection...')


def test_database_status(test_database):
    assert test_database['status'] == 'connected'


@pytest.fixture
def active_session():
    session = 'active_session'
    SESSIONS.append(session)
    yield session
    SESSIONS.clear()


def test_active_session(active_session):
    assert active_session in SESSIONS

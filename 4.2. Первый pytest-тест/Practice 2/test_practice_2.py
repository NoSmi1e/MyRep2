from primer import find_errors, get_score, get_supported_formats, get_user_info


def test_supports_jpeg():
    assert 'jpeg' in get_supported_formats()


def test_no_errors_found():
    assert not find_errors('корректные данные')


def test_score_is_in_valid_range():
    score = get_score()
    assert score > 50 and score < 100


def test_user_data():
    assert get_user_info() == {
        'id': 101,
        'name': 'Alice',
        'status': 'active',
    }

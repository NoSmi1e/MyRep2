#примеры функций для локального запуска тестов


def divide(a, b):
    return a / b


def get_user_by_id(user_id):
    if not isinstance(user_id, int):
        raise TypeError('Идентификатор должен быть целым числом')

    users = {1: {'id': 1, 'name': 'Alice'}}
    if user_id not in users:
        raise ValueError('Пользователь не найден')

    return users[user_id]


def set_new_password(password):
    if len(password) < 8:
        raise ValueError('Пароль слишком короткий')

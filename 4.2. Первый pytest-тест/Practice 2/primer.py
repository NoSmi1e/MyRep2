#Примеры функций


def get_supported_formats():
    return ['png', 'jpeg', 'gif']


def find_errors(data):
    if data == 'корректные данные':
        return []
    return ['Неизвестные данные']


def get_score():
    return 75


def get_user_info():
    return {'id': 101, 'name': 'Alice', 'status': 'active'}

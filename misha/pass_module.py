import random
from math import log2

LOWER = 'abcdefghijklmnopqrstuvwxyz'
UPPER = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
DIGITS = '0123456789'
SYMBOLS = '!@#$%^&*()-_=+[]{};:,.<>/?~'


def generate_password(length, use_upper=True, use_digits=True, use_symbols=True):
    """Генерация паролей"""
    if length <= 1:
        raise ValueError

    alphabet = LOWER
    if use_upper:
        alphabet += UPPER
    if use_digits:
        alphabet += DIGITS
    if use_symbols:
        alphabet += SYMBOLS

    result_pass = ''
    for i in range(length):
        result_pass += random.choice(alphabet)

    return result_pass


def find_classes(password):
    """Посчитать количество символов для каждого класса"""
    used_lower = sum(1 for ch in password if ch in LOWER)
    used_upper = sum(1 for ch in password if ch in UPPER)
    used_digits = sum(1 for ch in password if ch in DIGITS)
    used_symbols = sum(1 for ch in password if ch in SYMBOLS)

    return {'used_lower': used_lower, 'used_upper': used_upper, 'used_digits': used_digits,
            'used_symbols': used_symbols}


def estimate_entropy(password):
    """Посчитать энтропию пароля"""
    if len(password) == 0:
        return 0.0
    classes = find_classes(password)

    pool_size = 0
    if classes['used_lower'] > 0:
        pool_size += len(LOWER)
    if classes['used_upper'] > 0:
        pool_size += len(UPPER)
    if classes['used_digits'] > 0:
        pool_size += len(DIGITS)
    if classes['used_symbols'] > 0:
        pool_size += len(SYMBOLS)

    return round(len(password) * log2(pool_size), 3)


def is_strong(password, min_length=10, min_entropy=60.0, required_classes=3):
    """Проверить, сложен ли пароль, а также получить кол-во ошибок"""
    warnings = []
    flag_strong = True
    if len(password) < min_length:
        warnings.append('Length of your password is smaller then min length')
        flag_strong = False
    if estimate_entropy(password) < min_entropy:
        warnings.append('Entropy of your password is smaller then min entropy')
        flag_strong = False

    classes_counter = 0
    classes_used = find_classes(password)
    for value in classes_used.values():
        if value > 0:
            classes_counter += 1

    if classes_counter < required_classes:
        warnings.append('Number of used classes in your password is smaller then min classes number')
        flag_strong = False

    return flag_strong, warnings


def password_strength_feedback(password):
    """Логирование все информации по паролям"""
    flag_strong, warnings = is_strong(password)
    score = 100 - len(warnings) * 30

    return {
        'length': len(password),
        'entropy': estimate_entropy(password),
        'classes_used': find_classes(password),
        'warnings': warnings,
        'score': score
    }

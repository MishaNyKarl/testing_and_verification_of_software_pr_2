import pytest
from misha.pass_module import generate_password, find_classes, estimate_entropy, is_strong, password_strength_feedback
from misha.pass_module import UPPER, DIGITS, SYMBOLS


def test_generate_password_length():
    pw = generate_password(10)
    assert len(pw) == 10


def test_generate_password_invalid_length():
    with pytest.raises(ValueError):
        generate_password(1)


def test_generate_password_use_classes():
    pw = generate_password(12, False, False, False)
    counter = sum(1 for ch in pw if ch in UPPER) + sum(1 for ch in pw if ch in DIGITS) + sum(
        1 for ch in pw if ch in SYMBOLS)
    assert counter == 0


def test_find_classes_counter():
    classes = find_classes('abcABC123@!#')
    assert classes['used_lower'] == 3 and classes['used_upper'] == 3 and classes['used_digits'] == 3 and classes[
        'used_symbols'] == 3


def test_find_classes_zero_length():
    classes = find_classes('')
    assert list(classes.values()) == [0, 0, 0, 0]


def test_estimate_entropy_zero_length():
    assert estimate_entropy('') == 0.0


def test_estimate_entropy_strong_pass():
    assert estimate_entropy('MXnTa^SW0~R98Bk_tmhKPT{9q') == 161.893


def test_is_strong_strong_pass():
    assert is_strong('MXnTa^SW0~R98Bk_tmhKPT{9q') == (True, [])


def test_is_strong_exact_required_classes():
    pw = "abc1!"
    ok, warns = is_strong(pw, min_length=3, min_entropy=1, required_classes=3)
    assert ok is True
    assert "Number of used classes" not in "".join(warns)

def test_is_strong_weak_pass():
    assert is_strong('123') == (False, ['Length of your password is smaller then min length', 'Entropy of your password is smaller then min entropy', 'Number of used classes in your password is smaller then min classes number'])


def test_password_strength_feedback_strong_pass():
    assert password_strength_feedback('MXnTa^SW0~R98Bk_tmhKPT{9q') == {
        'length': 25,
        'classes_used': {
            'used_digits': 4,
            'used_lower': 7,
            'used_symbols': 4,
            'used_upper': 10
        },
        'entropy': 161.893,
        'warnings': [],
        'score': 100
    }


def test_password_strength_feedback_weak_pass():
    assert password_strength_feedback('123') == {
        'length': 3,
        'classes_used': {
            'used_digits': 3,
            'used_lower': 0,
            'used_symbols': 0,
            'used_upper': 0
        },
        'entropy': 9.966,
        'warnings': ['Length of your password is smaller then min length', 'Entropy of your password is smaller then min entropy', 'Number of used classes in your password is smaller then min classes number'],
        'score': 10
    }

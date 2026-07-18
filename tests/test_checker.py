from utils.checker import *


def test_length():
    assert check_length("Password123!") == True


def test_upper():
    assert check_uppercase("Password") == True


def test_lower():
    assert check_lowercase("PASSWORD") == False


def test_digit():
    assert check_digit("abc123") == True


def test_special():
    assert check_special("Hello@123") == True
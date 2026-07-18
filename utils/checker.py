import re


def check_length(password):
    return len(password) >= 8


def check_uppercase(password):
    return bool(re.search(r"[A-Z]", password))


def check_lowercase(password):
    return bool(re.search(r"[a-z]", password))


def check_digit(password):
    return bool(re.search(r"\d", password))


def check_special(password):
    return bool(re.search(r"[!@#$%^&*(),.?\":{}|<>]", password))


def calculate_score(*checks):
    return sum(checks)
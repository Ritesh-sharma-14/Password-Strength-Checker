from pathlib import Path


PASSWORD_FILE = (
    Path(__file__).parent.parent
    / "passwords"
    / "common_passwords.txt"
)


def is_common_password(password):

    if not PASSWORD_FILE.exists():
        return False

    with open(PASSWORD_FILE, "r") as file:

        passwords = {
            line.strip().lower()
            for line in file
        }

    return password.lower() in passwords
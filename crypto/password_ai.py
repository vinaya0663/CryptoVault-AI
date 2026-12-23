import random
import string


def generate_password(length=16):

    characters = (
        string.ascii_letters +
        string.digits +
        "!@#$%^&*()_+-="
    )

    password = ''.join(
        random.choice(characters)
        for _ in range(length)
    )

    return password


def password_strength(password):

    score = 0

    if len(password) >= 8:
        score += 1

    if any(c.isupper() for c in password):
        score += 1

    if any(c.islower() for c in password):
        score += 1

    if any(c.isdigit() for c in password):
        score += 1

    if any(not c.isalnum() for c in password):
        score += 1

    if score <= 2:
        return "Weak"

    elif score <= 4:
        return "Medium"

    else:
        return "Strong"
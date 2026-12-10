COMMON_PASSWORDS: set[str] = {
    "password",
    "password123",
    "123456789012",
    "qwerty123456",
    "admin1234567",
    "letmein12345",
    "welcome12345",
}


def check_password_weakness(password: str) -> list[str]:
    reasons: list[str] = []

    if len(password) < 12:
        reasons.append("Under 12 Characters")
    if not any(ch.isdigit() for ch in password):
        reasons.append("No Digit")
    if not any(ch.isupper() for ch in password):
        reasons.append("No Uppercase Letter")
    if not any(not ch.isalnum() for ch in password):
        reasons.append("No Symbol")
    if password.lower() in COMMON_PASSWORDS:
        reasons.append("In Common Password List")

    return reasons
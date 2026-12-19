import string

COMMON_PASSWORD = {
    "123456",
    "admin",
    "12345678",
    "123456789",
    "password",
    "12345",
    "Aa123456",
    "Pass@123",
    "P@ssw0rd1234",
    "qwerty",
}


def check_password_weakness(password):
    reason = []
    if len(password) < 12:
        reason.append("Under 12")
    if not any(char.isdigit() for char in password):
        reason.append("No Digit")
    if not any(char.isupper() for char in password):
        reason.append("No Uppercase")
    if not any(char in string.punctuation for char in password):
        reason.append("No Symbol")
    if password in COMMON_PASSWORD:
        reason.append("Common Password")
    return reason

from password_check import check_password_weakness


def test_strong_password_has_no_reasons():
    assert check_password_weakness("Str0ng!Pass#2026") == []


def test_short_common_password_flags_multiple_reasons():
    reasons = check_password_weakness("password")
    assert "Under 12 Characters" in reasons
    assert "No Digit" in reasons
    assert "No Uppercase Letter" in reasons
    assert "No Symbol" in reasons
    assert "In Common Password List" in reasons


def test_missing_symbol_and_uppercase():
    reasons = check_password_weakness("alllower12345")
    assert "No Uppercase Letter" in reasons
    assert "No Symbol" in reasons
    assert "Under 12 Characters" not in reasons
    assert "No Digit" not in reasons


def test_common_password_case_insensitive_check():
    assert "In Common Password List" in check_password_weakness("PASSWORD123")
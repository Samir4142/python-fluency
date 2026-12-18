from w1_password import check_password_weakness


def test_stong_password():
    assert check_password_weakness("Strong#Pass99x") == []
    assert check_password_weakness("Cr@zyWold##7800") == []


def test_few_reason():
    assert check_password_weakness("short") == [
        "Under 12",
        "No Digit",
        "No UpperCase",
        "No Symbol",
    ]


def test_common_password():
    assert check_password_weakness("P@ssw0rd1234") == ["Common Password"]


def test_empty_password():
    assert check_password_weakness("") == [
        "Under 12",
        "No Digit",
        "No UpperCase",
        "No Symbol",
    ]

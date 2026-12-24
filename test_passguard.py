from PassGuard import (
    estimate_entropy,
    check_common_password,
    check_keyboard_sequence,
    check_repeated_characters,
    check_year_pattern
)


def test_entropy():
    assert estimate_entropy("BlueTiger@Moon72") > 0


def test_common_password():
    assert check_common_password("Password123!") == True


def test_normal_password():
    assert check_common_password("BlueTigerMoon") == False


def test_keyboard_sequence():
    assert check_keyboard_sequence("Blueqwerty47!") == True


def test_no_keyboard_sequence():
    assert check_keyboard_sequence("BlueTigerMoon72") == False


def test_repeated_characters():
    assert check_repeated_characters("BlueaaaaTiger47!") == True


def test_no_repeated_characters():
    assert check_repeated_characters("BlueTiger47!") == False


def test_year_pattern():
    assert check_year_pattern("Kelechi@1998Pass") == True


def test_no_year_pattern():
    assert check_year_pattern("BlueTiger@Moon72") == False
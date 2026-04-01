import time

import pytest

from pages.key_presses_page import KeyPressesPage
from utilities import test_data

@pytest.fixture
def key_presses_setup(open_setup):
    key_presses_page = KeyPressesPage(open_setup)
    key_presses_page.click_key_presses_menu()
    return key_presses_page


def test_key_presses_alpha_numberic(key_presses_setup):
    alphanumeric_value = "abcdefghijklmn1234567"


    for char in alphanumeric_value:
        key_presses_setup.enter_field(char)

        current_result = key_presses_setup.get_result().strip()
        assert current_result == f"You entered: {char.upper()}"

def test_key_presses_special_keys(key_presses_setup):
    special_keys = ['Backspace', 'Space','Enter']

    for key in special_keys:
        key_presses_setup.enter_field(key)
        time.sleep(1)
        current_result = key_presses_setup.get_result().strip()
        if key == "Backspace":
            assert current_result == f"You entered: BACK_SPACE"
        elif key == "Enter":
            assert current_result == ""
        else:
            assert current_result == f"You entered: {key.upper()}"


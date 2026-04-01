import pytest

from pages.form_authentication_page import FormAuthenticationPage
from utilities import  test_data

@pytest.fixture
def authentication_setup(open_setup):
    authentication_page = FormAuthenticationPage(open_setup)
    authentication_page.click_form_authentication_menu()
    return authentication_page


def test_valid_login(authentication_setup):
    authentication_setup.login(test_data.form_authentication.credentials["valid_username"],
                               test_data.form_authentication.credentials["valid_password"])

    current_successful_message = authentication_setup.get_flash_message().strip()
    current_welcome_message = authentication_setup.get_welcome_message().strip()

    assert current_successful_message == "You logged into a secure area! ×"
    assert current_welcome_message == "Welcome to the Secure Area. When you are done click logout below."


def test_invalid_username(authentication_setup):
    authentication_setup.login(test_data.form_authentication.credentials["invalid_username"],
                               test_data.form_authentication.credentials["valid_password"])

    current_successful_message = authentication_setup.get_flash_message().strip()

    assert current_successful_message == "Your username is invalid! ×"

def test_invalid_password(authentication_setup):
    authentication_setup.login(test_data.form_authentication.credentials["valid_username"],
                               test_data.form_authentication.credentials["invalid_password"])

    current_successful_message = authentication_setup.get_flash_message().strip()

    assert current_successful_message == "Your password is invalid! ×"

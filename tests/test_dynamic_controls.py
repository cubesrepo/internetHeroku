import pytest

from pages.dynamic_controls_page import DynamicControlsPage


@pytest.fixture
def dynamic_control_setup(open_setup):
    dynamic_control_page = DynamicControlsPage(open_setup)
    dynamic_control_page.click_dynamic_control_menu()
    return dynamic_control_page

def test_add_remove_checkbox(dynamic_control_setup):
    dynamic_control_setup.click_button_one()

    assert dynamic_control_setup.get_message() == "It's gone!"
    assert dynamic_control_setup.click_checkbox() is None

    dynamic_control_setup.click_button_one()

    assert dynamic_control_setup.get_message() == "It's back!"
    assert dynamic_control_setup.click_checkbox() == "Ticked"

def test_add_remove_field(dynamic_control_setup):
    dynamic_control_setup.click_button_two()

    inputted_message = "Test input field enabled"
    assert dynamic_control_setup.get_message() == "It's enabled!"
    assert dynamic_control_setup.enter_input_field(inputted_message) == "Test input field enabled"

    dynamic_control_setup.click_button_two()

    assert dynamic_control_setup.get_message() == "It's disabled!"
    assert dynamic_control_setup.enter_input_field(inputted_message) == "Disabled"








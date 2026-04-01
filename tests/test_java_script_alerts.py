import time

import pytest

from pages.java_script_alerts_page import JavaScriptAlertsPage

@pytest.fixture
def java_script_alert_setup(open_setup):
    java_script_alert_page = JavaScriptAlertsPage(open_setup)
    java_script_alert_page.click_javascript_alerts_menu()
    return java_script_alert_page


def test_js_alert(java_script_alert_setup):
    java_script_alert_setup.page.on("dialog", java_script_alert_setup.handle_dialog)

    java_script_alert_setup.click_js_alert()

    assert java_script_alert_setup.alert_message == "I am a JS Alert"

    current_result = java_script_alert_setup.get_result().strip()

    assert current_result == "You successfully clicked an alert"

def test_js_confirm(java_script_alert_setup):
    java_script_alert_setup.page.on("dialog", java_script_alert_setup.handle_dialog)
    java_script_alert_setup.click_js_confirm()

    assert java_script_alert_setup.alert_message == "I am a JS Confirm"
    current_result = java_script_alert_setup.get_result().strip()
    assert current_result == "You clicked: Ok"

def test_js_confirm_cancel(java_script_alert_setup):
    java_script_alert_setup.page.on("dialog", java_script_alert_setup.handle_dialog_dismiss)
    java_script_alert_setup.click_js_confirm()

    assert java_script_alert_setup.alert_message == "I am a JS Confirm"
    current_result = java_script_alert_setup.get_result().strip()
    assert current_result == "You clicked: Cancel"

def test_js_prompt_accept(java_script_alert_setup):
    input_text = "Hello World"
    java_script_alert_setup.page.on("dialog", java_script_alert_setup.handle_dialog_input(input_text))
    java_script_alert_setup.click_js_prompt()

    assert java_script_alert_setup.alert_message == "I am a JS prompt"
    current_result = java_script_alert_setup.get_result().strip()
    assert current_result == f"You entered: {input_text}"

def test_js_prompt_no_value(java_script_alert_setup):
    input_text = ""
    java_script_alert_setup.page.on("dialog", java_script_alert_setup.handle_dialog_input(input_text))
    java_script_alert_setup.click_js_prompt()

    assert java_script_alert_setup.alert_message == "I am a JS prompt"
    current_result = java_script_alert_setup.get_result().strip()
    assert current_result == f"You entered:"

def test_js_prompt_cancel(java_script_alert_setup):
    input_text = "Hello World"
    java_script_alert_setup.page.on("dialog", java_script_alert_setup.handle_dialog_input(input_text, "cancel"))
    java_script_alert_setup.click_js_prompt()

    assert java_script_alert_setup.alert_message == "I am a JS prompt"
    current_result = java_script_alert_setup.get_result().strip()
    assert current_result == f"You entered: null"
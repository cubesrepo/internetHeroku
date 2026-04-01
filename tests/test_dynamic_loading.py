import pytest

from pages.dynamic_loading_page import DynamicLoadingPage


@pytest.fixture
def dynamic_loading_setup(open_setup):
    dynamic_loading_page = DynamicLoadingPage(open_setup)
    dynamic_loading_page.click_dynamic_loading()
    return dynamic_loading_page

def test_element_visible_one(dynamic_loading_setup):
    dynamic_loading_setup.element_visible_one()
    hello_world = dynamic_loading_setup.hello_world()

    assert hello_world == "Hello World!"

def test_element_hidden_one(dynamic_loading_setup):
    dynamic_loading_setup.element_hidden_one()
    hello_world = dynamic_loading_setup.hello_world()

    assert hello_world is None

def test_element_visible_two(dynamic_loading_setup):
    dynamic_loading_setup.element_visible_two()
    hello_world = dynamic_loading_setup.hello_world()

    assert hello_world == "Hello World!"

def test_element_hidden_two(dynamic_loading_setup):
    dynamic_loading_setup.element_hidden_two()
    hello_world = dynamic_loading_setup.hello_world()

    assert hello_world is None
import pytest

from pages.jquery_page import JqueryPage


@pytest.fixture
def jquery_setup(open_setup):
    jquery_page = JqueryPage(open_setup)
    jquery_page.click_jquery_menu()
    yield jquery_page


def test_enabled(jquery_setup):
    jquery_setup.enabled()

    assert jquery_setup.page.url == "https://the-internet.herokuapp.com/jqueryui"
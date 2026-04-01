import pytest

from pages.floating_menu_page import FloatingMenuPage


@pytest.fixture
def floating_setup(open_setup):
    floating_menu = FloatingMenuPage(open_setup)
    floating_menu.click_floating_menu()
    return floating_menu


def test_current_url(floating_setup):
    menus = ['home', 'news', 'contact', 'about']

    for menu in menus:
        floating_setup.page.click(f"a[href='#{menu}']")

        assert floating_setup.page.url == f"https://the-internet.herokuapp.com/floating_menu#{menu}"


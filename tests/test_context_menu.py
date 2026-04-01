import pytest

from pages.context_menu_page import ContextMenuPage


@pytest.fixture
def context_menu_setup(open_setup):
    context_menu_page = ContextMenuPage(open_setup)
    context_menu_page.click_context_menu()

    return context_menu_page

def test_hot_spot(context_menu_setup):
    context_menu_setup.page.on("dialog", context_menu_setup.handle_dialog)
    context_menu_setup.click_hot_spot(False)

    assert context_menu_setup.dialog_message == "You selected a context menu"
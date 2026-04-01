import pytest
import time
from pages.entry_ad_page import EntryAdPage


@pytest.fixture
def entry_ad_setup(open_setup):
    entry_ad_page = EntryAdPage(open_setup)
    entry_ad_page.click_entry_ad_menu()
    return entry_ad_page

def test_entry_ad_modal(entry_ad_setup):
    assert entry_ad_setup.check_modal_visibility() == "visible"

    entry_ad_setup.click_close_btn()
    entry_ad_setup.page.reload()

    assert entry_ad_setup.check_modal_visibility() == "hidden"

    entry_ad_setup.click_click_here()
    time.sleep(1)
    entry_ad_setup.page.reload()

    assert entry_ad_setup.check_modal_visibility() == "visible"
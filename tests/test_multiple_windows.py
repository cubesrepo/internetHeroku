import pytest

from pages.multiple_windows_page import MultipleWindowsPage
import re

@pytest.fixture
def multiple_windows_setup(open_setup):
    multiple_windows_page = MultipleWindowsPage(open_setup)
    multiple_windows_page.click_multiple_windows_menu()
    return multiple_windows_page


def test_multiple_windows(multiple_windows_setup):
    new_tabs = []
    for i in range(5):
        new_tab = multiple_windows_setup.click_new_window()
        new_tabs.append(new_tab)

        assert new_tab.title() == "New Window"
        body = new_tab.locator("body").inner_text()

        assert body == "New Window"
    for tab in new_tabs:
        tab.close()

    body = multiple_windows_setup.page.locator("body").inner_text()
    body_value = re.sub(r"\s", " ", body).strip()

    assert body_value == "Opening a new window Click Here Powered by Elemental Selenium"
import pytest

from pages.status_code_page import StatusCodePage

@pytest.fixture
def status_code_setup(open_setup):
    status_code_page = StatusCodePage(open_setup)
    status_code_page.click_status_code_menu()
    return status_code_page


def test_status_code(status_code_setup):
    status_codes = ['200', '301','404','500']
    for status in status_codes:
        status_code_setup.page.click(f"a[href='status_codes/{status}']")

        assert status_code_setup.page.url == f"https://the-internet.herokuapp.com/status_codes/{status}"

        status_code_setup.click_home()
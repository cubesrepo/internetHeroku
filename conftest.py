import pytest

from pages.basic_auth_page import BasicAuthPage


@pytest.fixture
def open_setup(page):
    basic_auth_page = BasicAuthPage(page)
    basic_auth_page.open()
    yield page
    page.close()
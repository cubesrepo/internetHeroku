import pytest
from playwright.sync_api import sync_playwright, HttpCredentials

from pages.basic_auth_page import BasicAuthPage


@pytest.fixture
def browser_context():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(
            http_credentials=HttpCredentials(
                username="user",
                password="admin",
            )
        )
        yield context
        browser.close()

@pytest.fixture
def page(browser_context):
    page = browser_context.new_page()
    yield page
    page.close()


def test_basic_auth(page):
    basic_auth_page = BasicAuthPage(page)
    basic_auth_page.open()
    basic_auth_page.click_basic_auth()
import pytest

from pages.hover_page import HoverPage


@pytest.fixture
def hover_setup(open_setup):
    hover_page = HoverPage(open_setup)
    hover_page.click_hover_menu()
    yield hover_page


def test_hover(hover_setup):
    user_number = 0

    for locator in range(0, 3):
        user_number +=1

        image_1 = f".figure >> nth={locator}"

        hover_setup.page.hover(image_1)
        user_text = hover_setup.page.locator(f".figcaption h5").nth(locator).inner_text().strip()

        assert user_text == f"name: user{str(user_number)}"
    user_number = 3
    for locator in range(2, 0, -1):
        image_1 = f".figure >> nth={locator}"

        hover_setup.page.hover(image_1)
        user_text = hover_setup.page.locator(f".figcaption h5").nth(locator).inner_text().strip()

        assert user_text == f"name: user{str(user_number)}"

        user_number -= 1



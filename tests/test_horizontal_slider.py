import pytest

from pages.horizontal_slider_page import HorizontalSliderPage


@pytest.fixture
def horizontal_slider_setup(open_setup):
    horizontal_slider_page = HorizontalSliderPage(open_setup)
    horizontal_slider_page.click_horizontal_slider_menu()
    return horizontal_slider_page


def test_slider(horizontal_slider_setup):
    for i in range(1, 6):
        horizontal_slider_setup.slide(str(i))
        assert horizontal_slider_setup.get_range().strip() == str(i)

    for i in range(5, 0, -1):
        horizontal_slider_setup.slide(str(i))
        assert horizontal_slider_setup.get_range().strip() == str(i)


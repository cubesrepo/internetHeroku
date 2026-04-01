
from utilities import test_data

class HorizontalSliderPage:
    def __init__(self, page):
        self.page = page

    def click_horizontal_slider_menu(self):
        self.page.click(test_data.menu.horizontal_slider_menu)

    def slide(self, value):
        self.page.fill(test_data.horizontal_slider.slider, value)

    def get_range(self):
        return self.page.text_content(test_data.horizontal_slider.range)
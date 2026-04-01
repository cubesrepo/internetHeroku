

from utilities import test_data

class HoverPage:
    def __init__(self, page):
        self.page = page

    def click_hover_menu(self):
        self.page.click(test_data.menu.hovers_menu)


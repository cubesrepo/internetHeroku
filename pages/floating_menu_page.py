
from utilities import test_data

class FloatingMenuPage:
    def __init__(self, page):
        self.page = page

    def click_floating_menu(self):
        self.page.click(test_data.menu.floating_menu_menu)



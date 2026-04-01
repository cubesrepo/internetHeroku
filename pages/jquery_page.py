
from utilities import test_data

class JqueryPage:
    def __init__(self, page):
        self.page = page

    def click_jquery_menu(self):
        self.page.click(test_data.menu.jquery_ui_menu_menu)

    def enabled(self):
        locator_enabled = self.page.locator(test_data.jquery_ui_menu.enabled)
        locator_enabled.hover()

        back_to_jquery_locator = self.page.locator(test_data.jquery_ui_menu.back_to_jquery)
        back_to_jquery_locator.click()





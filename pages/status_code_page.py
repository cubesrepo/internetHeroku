

from utilities import test_data

class StatusCodePage:
    def __init__(self, page):
        self.page = page


    def click_status_code_menu(self):
        self.page.click(test_data.menu.status_codes_menu)

    def click_home(self):
        self.page.click(test_data.StatusCodes.home)
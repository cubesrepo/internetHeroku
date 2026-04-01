
from utilities import test_data

class BasicAuthPage:
    def __init__(self, page):
        self.page = page

    def open(self):
        self.page.goto(test_data.base_url)

    def click_basic_auth(self):
        self.page.click(test_data.menu.basic_auth_menu)


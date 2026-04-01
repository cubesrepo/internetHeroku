
from utilities import test_data

class ChallengingDomPage:
    def __init__(self, page):
        self.page = page

    def click_challenging_dom(self):
        self.page.click(test_data.menu.challenging_dom_menu)
    def click_button_one(self):
        self.page.click(test_data.challenging_dom.button_1)
    def click_button_two(self):
        self.page.click(test_data.challenging_dom.button_2)
    def click_button_three(self):
        self.page.click(test_data.challenging_dom.button_3)
    def button(self):
        self.click_challenging_dom()
        self.click_button_one()
        self.click_button_two()
        self.click_button_three()




from utilities import test_data

class KeyPressesPage:
    def __init__(self, page):
        self.page = page

    def click_key_presses_menu(self):
        self.page.click(test_data.menu.key_presses_menu)

    def enter_field(self, enter_value):
        if enter_value in ['Backspace', 'Space','Enter']:
            self.page.locator(test_data.KeyPresses.input_field).press(enter_value)
        else:
            self.page.type(test_data.KeyPresses.input_field, enter_value)

    def get_result(self):
        return self.page.inner_text(test_data.KeyPresses.result)



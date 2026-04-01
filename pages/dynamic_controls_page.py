
from utilities import test_data

class DynamicControlsPage:
    def __init__(self, page):
        self.page = page

    def click_dynamic_control_menu(self):
        self.page.click(test_data.menu.dynamic_controls_menu)

    def click_button_one(self):
        self.page.click(test_data.dynamic_controls.button_one)

    def click_button_two(self):
        self.page.click(test_data.dynamic_controls.button_two)

    def click_checkbox(self):
        locator = self.page.locator(test_data.dynamic_controls.check_box)
        try:
            locator.click(timeout=3000)
            return "Ticked"
        except:
            return None

    def enter_input_field(self, input_field_message):
        locator = self.page.locator(test_data.dynamic_controls.input_field)
        try:
            locator.fill(input_field_message, timeout=3000)
            return locator.input_value()
        except:
            return "Disabled"

    def get_message(self):
        return self.page.text_content(test_data.dynamic_controls.message).strip()





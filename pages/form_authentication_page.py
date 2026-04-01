

from utilities import test_data
import re

class FormAuthenticationPage:
    def __init__(self, page):
        self.page = page

    def click_form_authentication_menu(self):
        self.page.click(test_data.menu.form_authentication_menu)

    def enter_username_password(self, username, password):
        self.page.fill(test_data.form_authentication.username, username)
        self.page.fill(test_data.form_authentication.password, password)

    def click_login_btn(self):
        self.page.click(test_data.form_authentication.login_btn)

    def get_flash_message(self):
        locator = self.page.text_content(test_data.form_authentication.flash_message)
        flash_message = re.sub(r"\s+", " ", locator)
        return flash_message

    def get_welcome_message(self):
        return self.page.text_content(test_data.form_authentication.welcome_secure_area)

    def login(self, username, password):
        self.enter_username_password(username, password)
        self.click_login_btn()







from utilities import test_data

class DynamicLoadingPage:
    def __init__(self, page):
        self.page = page

    def click_dynamic_loading(self):
        self.page.click(test_data.menu.dynamic_loading_menu)

    def click_dynamic_loading_one(self):
        self.page.click(test_data.dynamic_loading.dynamic_loading_1)

    def click_dynamic_loading_two(self):
        self.page.click(test_data.dynamic_loading.dynamic_loading_2)

    def click_start(self):
        self.page.click(test_data.dynamic_loading.start_btn)

    def hello_world(self):
        finish = self.page.locator(test_data.dynamic_loading.finish)
        try:
            finish.wait_for(state="visible", timeout=5000)
            return self.page.locator(test_data.dynamic_loading.hello_world).inner_text().strip()
        except:
            return None

    def element_visible_one(self):
        self.click_dynamic_loading_one()
        self.click_start()

    def element_hidden_one(self):
        self.click_dynamic_loading_one()


    def element_visible_two(self):
        self.click_dynamic_loading_two()
        self.click_start()

    def element_hidden_two(self):
        self.click_dynamic_loading_two()







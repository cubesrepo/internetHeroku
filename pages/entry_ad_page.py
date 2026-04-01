
from utilities import test_data


class EntryAdPage:
    def __init__(self, page):
        self.page = page

    def click_entry_ad_menu(self):
        self.page.click(test_data.menu.entry_ad_menu)
    def click_close_btn(self):
        self.page.click(test_data.entry_ad.close_btn)

    def click_click_here(self):
        self.page.click(test_data.entry_ad.click_here)

    def check_modal_visibility(self):
        locator = self.page.locator(test_data.entry_ad.modal)
        try:
            locator.wait_for(state="visible", timeout=4000)
            return "visible"
        except:
            return "hidden"

from utilities import test_data


class MultipleWindowsPage:
    def __init__(self, page):
        self.page = page

    def click_multiple_windows_menu(self):
        self.page.click(test_data.menu.multiple_windows_menu)

    def click_new_window(self):
        with self.page.context.expect_page() as new_page_info:
            self.page.click(test_data.MultipleWindows.click_here)

        new_tab = new_page_info.value
        new_tab.wait_for_load_state()

        return new_tab




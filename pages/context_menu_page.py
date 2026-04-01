from tkinter import dialog

from utilities import test_data

class ContextMenuPage:
    def __init__(self, page):
        self.page = page
        self.dialog_message = None

    def click_context_menu(self):
        self.page.click(test_data.menu.context_menu)

    def right_click_hot_spot(self):
        self.page.locator(test_data.context.hot_spot).click(button="right")
    def left_click_hot_spot(self):
        self.page.click(test_data.context.hot_spot)
    def handle_dialog(self, dialog):
        self.dialog_message = dialog.message
        dialog.accept()

    def click_hot_spot(self, left=True):
        if left:
            self.left_click_hot_spot()
        else:
            self.right_click_hot_spot()




from utilities import test_data

class DragDropPage:
    def __init__(self, page):
        self.page = page

    def click_drag_drop_menu(self):
        self.page.click(test_data.menu.drag_and_drop_menu)

    def drag_and_drop(self):
        for i in range(5):
            source = self.page.locator(test_data.drag_and_drop.source)
            target = self.page.locator(test_data.drag_and_drop.target)

            source.drag_to(target)




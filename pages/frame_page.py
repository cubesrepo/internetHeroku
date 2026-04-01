
from utilities import test_data
import re

class FramePage:
    def __init__(self, page):
        self.page = page

    def click_nested_frame_menu(self):
        self.page.click(test_data.menu.frames_menu)

    def click_nested(self):
        self.page.click(test_data.frames.nested_frames)



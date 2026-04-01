
from utilities import test_data

class FileDownloadPage:
    def __init__(self, page):
        self.page = page

    def click_fie_download_menu(self):
        self.page.click(test_data.menu.file_download_menu)

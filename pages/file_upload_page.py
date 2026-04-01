

from utilities import test_data

class FileUploadPage:
    def __init__(self, page):
        self.page = page

    def click_upload_file_menu(self):
        self.page.click(test_data.menu.file_upload_menu)

    def upload_file_directly(self):
        file_name = "/Users/leonardacube/Downloads/GoogleDrive.dmg"
        self.page.set_input_files(test_data.file_upload.choose_file, file_name)

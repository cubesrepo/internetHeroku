import pytest

from pages.file_upload_page import FileUploadPage


@pytest.fixture
def file_upload_setup(open_setup):
    file_upload_page = FileUploadPage(open_setup)
    file_upload_page.click_upload_file_menu()
    return file_upload_page


def test_upload(file_upload_setup):
    file_upload_setup.upload_file_directly()
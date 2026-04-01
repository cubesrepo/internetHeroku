import pytest

from pages.file_download_page import FileDownloadPage
from utilities import test_data


@pytest.fixture
def file_download_setup(open_setup):
    fileDownloadPage = FileDownloadPage(open_setup)
    fileDownloadPage.click_fie_download_menu()
    return fileDownloadPage

def test_file_download(file_download_setup):

    with file_download_setup.page.expect_download() as download_info:
        file_download_setup.page.click(test_data.file_download.test_upload_txt)

    download = download_info.value

    assert download.suggested_filename == "test-upload.txt"
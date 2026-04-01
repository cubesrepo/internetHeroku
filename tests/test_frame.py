import pytest

from pages.frame_page import FramePage
import re
from utilities import test_data
@pytest.fixture
def frame_setup(open_setup):
    frame_page = FramePage(open_setup)
    frame_page.click_nested_frame_menu()
    return frame_page


def test_frame_body(frame_setup):
    frame_setup.click_nested()
    locators_frames = ['left', 'middle', 'right','bottom']

    for frame_locator in locators_frames:
        frame = frame_setup.page.frame(name=f"frame-{frame_locator}")
        current_result_body = re.sub(
            r"\s+",
            " ",
            frame.locator(test_data.frames.body).text_content().strip()
        )
        assert current_result_body == frame_locator.upper()
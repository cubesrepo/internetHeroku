import pytest

from pages.drag_drop_page import DragDropPage

@pytest.fixture
def drag_drop_setup(open_setup):
    return DragDropPage(open_setup)

def test_drag_drop(drag_drop_setup):
    drag_drop_setup.click_drag_drop_menu()
    drag_drop_setup.drag_and_drop()
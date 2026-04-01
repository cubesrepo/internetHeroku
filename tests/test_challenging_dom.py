import time

import pytest

from pages.challenging_dom_page import ChallengingDomPage


@pytest.fixture
def challenging_dom_setup(open_setup):
    challengingDomPage = ChallengingDomPage(open_setup)
    return challengingDomPage


def test_button(challenging_dom_setup):
    challenging_dom_setup.button()





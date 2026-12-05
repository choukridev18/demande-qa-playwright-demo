from playwright.sync_api import Page
import pytest
from pages.booking import BookingPage

BASE_URL = "http://127.0.0.1:5002"


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "viewport": {"width": 1280, "height": 720},
    }


@pytest.fixture(autouse=True)
def reset(page: Page):
    page.request.post(f"{BASE_URL}/reset")
    yield


@pytest.fixture
def fill_all_info_valid(page: Page):
    book = BookingPage(page)
    book.navigate()
    book.fill_name("choukri")
    book.fill_date("12/12/2026")
    book.select_gests_number("3")
    book.submit()

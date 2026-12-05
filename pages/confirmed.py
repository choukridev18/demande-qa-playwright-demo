from playwright.sync_api import Page


class ConfirmedPage:
    URL = "http://127.0.0.1:5002"

    def __init__(self, page: Page):
        self.page = page

    def get_confirm_message_succes(self) -> str:
        return self.page.locator("#success-message").inner_text()

    def get_name_user(self) -> str:
        return self.page.locator("#guest-name").inner_text()

    def get_date_user(self) -> str:
        return self.page.locator("#booking-date").inner_text()

    def get_guests_count_user(self) -> str:
        return self.page.locator("#guest-count").inner_text()

    def click_new_booking(self) -> None:
        self.page.get_by_role("link", name="Nouvelle réservation").click()

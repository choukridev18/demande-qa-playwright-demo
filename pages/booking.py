from playwright.sync_api import Page


class BookingPage:
    URL = "http://127.0.0.1:5002"

    def __init__(self, page: Page):
        self.page = page

    def navigate(self) -> None:
        self.page.goto(self.URL)

    def fill_name(self, name: str) -> None:
        self.page.get_by_label("Votre nom").fill(name)

    def fill_date(self, date: str) -> None:
        self.page.get_by_label("Date souhaitée").fill(date)

    def select_gests_number(self, count: str) -> None:
        self.page.get_by_label("Nombre de convives").select_option(value=count)

    def submit(self) -> None:
        self.page.get_by_role("button", name="Réserver").click()

    def get_error_message(self) -> str:
        return self.page.locator("#error-message").inner_text()

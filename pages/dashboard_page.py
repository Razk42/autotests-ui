from playwright.sync_api import Page, expect

from pages.base_page import BasePage


class DashboardPage(BasePage):
    """
    Страница Dashboard.
    """

    def __init__(self, page: Page):
        """
        :param page: Страница браузера, с которой работает Page Object.
        """
        super().__init__(page)

        self.dashboard_title = page.get_by_test_id(
            "dashboard-toolbar-title-text"
        )

    def check_visible_dashboard_title(self) -> None:
        """
        Проверяет, что отображается заголовок "Dashboard".
        """
        expect(self.dashboard_title).to_be_visible()
        expect(self.dashboard_title).to_have_text("Dashboard")

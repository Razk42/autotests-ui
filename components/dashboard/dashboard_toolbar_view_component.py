from playwright.sync_api import Page, expect

from components.base_component import BaseComponent


class DashboardToolbarViewComponent(BaseComponent):
    """
    Панель с заголовком на странице Dashboard.
    """

    def __init__(self, page: Page):
        """
        :param page: Страница браузера, на которой находится компонент.
        """
        super().__init__(page)

        self.title = page.get_by_test_id("dashboard-toolbar-title-text")

    def check_visible(self) -> None:
        """
        Проверяет, что отображается заголовок "Dashboard".
        """
        expect(self.title).to_be_visible()
        expect(self.title).to_have_text("Dashboard")

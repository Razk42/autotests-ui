import allure
from playwright.sync_api import Page

from components.base_component import BaseComponent
from elements.text import Text


class DashboardToolbarViewComponent(BaseComponent):
    """
    Панель с заголовком на странице Dashboard.
    """

    def __init__(self, page: Page):
        """
        :param page: Страница браузера, на которой находится компонент.
        """
        super().__init__(page)

        self.title = Text(
            page,
            "dashboard-toolbar-title-text",
            "Title"
        )

    @allure.step("Check visible dashboard toolbar view")
    def check_visible(self) -> None:
        """
        Проверяет, что отображается заголовок "Dashboard".
        """
        self.title.check_visible()
        self.title.check_have_text("Dashboard")

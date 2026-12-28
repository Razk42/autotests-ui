from playwright.sync_api import Page, expect

from components.base_component import BaseComponent


class NavbarComponent(BaseComponent):
    """
    Верхняя панель с названием приложения и приветствием.
    """

    def __init__(self, page: Page):
        """
        :param page: Страница браузера, на которой находится компонент.
        """
        super().__init__(page)

        self.app_title = page.get_by_test_id(
            "navigation-navbar-app-title-text"
        )
        self.welcome_title = page.get_by_test_id(
            "navigation-navbar-welcome-title-text"
        )

    def check_visible(self, username: str) -> None:
        """
        Проверяет отображение названия приложения и приветствия.

        :param username: Имя авторизованного пользователя.
        """
        expect(self.app_title).to_be_visible()
        expect(self.app_title).to_have_text("UI Course")

        expect(self.welcome_title).to_be_visible()
        expect(self.welcome_title).to_have_text(f"Welcome, {username}!")

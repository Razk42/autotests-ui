import allure
from playwright.sync_api import Page

from components.base_component import BaseComponent
from elements.text import Text


class NavbarComponent(BaseComponent):
    """
    Верхняя панель с названием приложения и приветствием.
    """

    def __init__(self, page: Page):
        """
        :param page: Страница браузера, на которой находится компонент.
        """
        super().__init__(page)

        self.app_title = Text(
            page,
            "navigation-navbar-app-title-text",
            "App title"
        )
        self.welcome_title = Text(
            page,
            "navigation-navbar-welcome-title-text",
            "Welcome title"
        )

    @allure.step('Check visible navbar for user "{username}"')
    def check_visible(self, username: str) -> None:
        """
        Проверяет отображение названия приложения и приветствия.

        :param username: Имя авторизованного пользователя.
        """
        self.app_title.check_visible()
        self.app_title.check_have_text("UI Course")

        self.welcome_title.check_visible()
        self.welcome_title.check_have_text(f"Welcome, {username}!")

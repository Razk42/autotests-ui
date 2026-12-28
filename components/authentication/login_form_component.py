import allure
from playwright.sync_api import Page

from components.base_component import BaseComponent
from elements.input import Input


class LoginFormComponent(BaseComponent):
    """
    Форма авторизации.
    """

    def __init__(self, page: Page):
        """
        :param page: Страница браузера, на которой находится компонент.
        """
        super().__init__(page)

        self.email_input = Input(
            page,
            "login-form-email-input",
            "Email"
        )
        self.password_input = Input(
            page,
            "login-form-password-input",
            "Password"
        )

    @allure.step("Fill login form")
    def fill(self, email: str, password: str) -> None:
        """
        Заполняет форму авторизации и проверяет введенные значения.

        :param email: Email пользователя.
        :param password: Пароль пользователя.
        """
        self.email_input.fill(email)
        self.email_input.check_have_value(email)

        self.password_input.fill(password)
        self.password_input.check_have_value(password)

    @allure.step("Check visible login form")
    def check_visible(self, email: str, password: str) -> None:
        """
        Проверяет отображение и значения полей формы.

        :param email: Email пользователя.
        :param password: Пароль пользователя.
        """
        self.email_input.check_visible()
        self.email_input.check_have_value(email)

        self.password_input.check_visible()
        self.password_input.check_have_value(password)

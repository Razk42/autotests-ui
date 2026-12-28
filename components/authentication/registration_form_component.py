from playwright.sync_api import Page, expect

from components.base_component import BaseComponent


class RegistrationFormComponent(BaseComponent):
    """
    Форма регистрации.
    """

    def __init__(self, page: Page):
        """
        :param page: Страница браузера, на которой находится компонент.
        """
        super().__init__(page)

        self.email_input = page.get_by_test_id(
            "registration-form-email-input"
        ).locator("input")
        self.username_input = page.get_by_test_id(
            "registration-form-username-input"
        ).locator("input")
        self.password_input = page.get_by_test_id(
            "registration-form-password-input"
        ).locator("input")

    def fill(self, email: str, username: str, password: str) -> None:
        """
        Заполняет форму регистрации и проверяет введенные значения.

        :param email: Email пользователя.
        :param username: Имя пользователя.
        :param password: Пароль пользователя.
        """
        self.email_input.fill(email)
        expect(self.email_input).to_have_value(email)

        self.username_input.fill(username)
        expect(self.username_input).to_have_value(username)

        self.password_input.fill(password)
        expect(self.password_input).to_have_value(password)

    def check_visible(self, email: str, username: str, password: str) -> None:
        """
        Проверяет отображение и значения полей формы.

        :param email: Email пользователя.
        :param username: Имя пользователя.
        :param password: Пароль пользователя.
        """
        expect(self.email_input).to_be_visible()
        expect(self.email_input).to_have_value(email)

        expect(self.username_input).to_be_visible()
        expect(self.username_input).to_have_value(username)

        expect(self.password_input).to_be_visible()
        expect(self.password_input).to_have_value(password)

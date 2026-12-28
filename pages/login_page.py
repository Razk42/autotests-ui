from playwright.sync_api import Page, expect

from pages.base_page import BasePage


class LoginPage(BasePage):
    """
    Страница авторизации.
    """

    def __init__(self, page: Page):
        """
        :param page: Страница браузера, с которой работает Page Object.
        """
        super().__init__(page)

        self.email_input = page.get_by_test_id(
            "login-form-email-input"
        ).locator("input")
        self.password_input = page.get_by_test_id(
            "login-form-password-input"
        ).locator("input")
        self.login_button = page.get_by_test_id("login-page-login-button")
        self.registration_link = page.get_by_test_id(
            "login-page-registration-link"
        )
        self.wrong_email_or_password_alert = page.get_by_test_id(
            "login-page-wrong-email-or-password-alert"
        )

    def fill_login_form(self, email: str, password: str) -> None:
        """
        Заполняет форму авторизации и проверяет введенные значения.

        :param email: Email пользователя.
        :param password: Пароль пользователя.
        """
        self.email_input.fill(email)
        expect(self.email_input).to_have_value(email)

        self.password_input.fill(password)
        expect(self.password_input).to_have_value(password)

    def click_login_button(self) -> None:
        """
        Нажимает на кнопку "Login".
        """
        self.login_button.click()

    def click_registration_link(self) -> None:
        """
        Нажимает на ссылку "Registration".
        """
        self.registration_link.click()

    def check_visible_wrong_email_or_password_alert(self) -> None:
        """
        Проверяет, что отображается алерт с ошибкой авторизации.
        """
        expect(self.wrong_email_or_password_alert).to_be_visible()
        expect(self.wrong_email_or_password_alert).to_have_text(
            "Wrong email or password"
        )

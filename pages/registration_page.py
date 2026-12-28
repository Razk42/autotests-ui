from playwright.sync_api import Page

from components.authentication.registration_form_component import (
    RegistrationFormComponent,
)
from pages.base_page import BasePage


class RegistrationPage(BasePage):
    """
    Страница регистрации.
    """

    def __init__(self, page: Page):
        """
        :param page: Страница браузера, с которой работает Page Object.
        """
        super().__init__(page)

        self.registration_form = RegistrationFormComponent(page)

        self.registration_button = page.get_by_test_id(
            "registration-page-registration-button"
        )
        self.login_link = page.get_by_test_id("registration-page-login-link")

    def click_registration_button(self) -> None:
        """
        Нажимает на кнопку "Registration".
        """
        self.registration_button.click()

    def click_login_link(self) -> None:
        """
        Нажимает на ссылку "Login".
        """
        self.login_link.click()

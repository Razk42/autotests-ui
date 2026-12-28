import pytest

from pages.login_page import LoginPage

LOGIN_URL = (
    "https://nikita-filonov.github.io/"
    "qa-automation-engineer-ui-course/#/auth/login"
)


@pytest.mark.regression
@pytest.mark.authorization
@pytest.mark.parametrize(
    "email, password",
    [
        # Невалидные email и password
        ("user.name@gmail.com", "password"),
        # Невалидный email и пустой password (два пробела)
        ("user.name@gmail.com", "  "),
        # Пустой email (два пробела) и невалидный password
        ("  ", "password")
    ]
)
def test_wrong_email_or_password_authorization(
        login_page: LoginPage,
        email: str,
        password: str
):
    login_page.visit(LOGIN_URL)
    login_page.login_form.fill(email=email, password=password)
    login_page.login_form.check_visible(email=email, password=password)
    login_page.click_login_button()
    login_page.check_visible_wrong_email_or_password_alert()

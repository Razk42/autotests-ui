import pytest
from playwright.sync_api import Page, expect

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
        chromium_page: Page,
        email: str,
        password: str
):
    chromium_page.goto(LOGIN_URL)

    email_input = chromium_page.get_by_test_id("login-form-email-input")
    email_input.locator("input").fill(email)

    password_input = chromium_page.get_by_test_id("login-form-password-input")
    password_input.locator("input").fill(password)

    login_button = chromium_page.get_by_test_id("login-page-login-button")
    login_button.click()

    wrong_email_or_password_alert = chromium_page.get_by_test_id(
        "login-page-wrong-email-or-password-alert"
    )
    expect(wrong_email_or_password_alert).to_be_visible()
    expect(wrong_email_or_password_alert).to_have_text(
        "Wrong email or password"
    )

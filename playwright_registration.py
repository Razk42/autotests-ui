from playwright.sync_api import expect, sync_playwright

REGISTRATION_URL = (
    "https://nikita-filonov.github.io/"
    "qa-automation-engineer-ui-course/#/auth/registration"
)

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto(REGISTRATION_URL)

    email_input = page.get_by_test_id("registration-form-email-input")
    email_input.locator("input").fill("user.name@gmail.com")

    username_input = page.get_by_test_id("registration-form-username-input")
    username_input.locator("input").fill("username")

    password_input = page.get_by_test_id("registration-form-password-input")
    password_input.locator("input").fill("password")

    registration_button = page.get_by_test_id(
        "registration-page-registration-button"
    )
    registration_button.click()

    dashboard_title = page.get_by_test_id("dashboard-toolbar-title-text")
    expect(dashboard_title).to_be_visible()
    expect(dashboard_title).to_have_text("Dashboard")

    browser.close()

import pytest
from playwright.sync_api import Page, Playwright, expect

REGISTRATION_URL = (
    "https://nikita-filonov.github.io/"
    "qa-automation-engineer-ui-course/#/auth/registration"
)
BROWSER_STATE_FILE = "browser-state.json"


@pytest.fixture
def chromium_page(playwright: Playwright) -> Page:
    """
    Открывает новую страницу браузера без авторизации.

    :param playwright: Экземпляр Playwright из плагина pytest-playwright.
    :return: Новая страница браузера.
    """
    browser = playwright.chromium.launch(headless=False)

    # Передаем страницу в тест, после теста закрываем браузер
    yield browser.new_page()
    browser.close()


@pytest.fixture(scope="session")
def initialize_browser_state(playwright: Playwright) -> None:
    """
    Регистрирует нового пользователя и сохраняет состояние браузера.
    Выполняется один раз за тестовую сессию.

    :param playwright: Экземпляр Playwright из плагина pytest-playwright.
    """
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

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

    # Ждем окончания регистрации, чтобы сохранить готовое состояние
    dashboard_title = page.get_by_test_id("dashboard-toolbar-title-text")
    expect(dashboard_title).to_be_visible()

    context.storage_state(path=BROWSER_STATE_FILE)
    browser.close()


@pytest.fixture
def chromium_page_with_state(
        initialize_browser_state,
        playwright: Playwright
) -> Page:
    """
    Открывает новую страницу браузера с сохраненным состоянием.

    :param initialize_browser_state: Фикстура, сохраняющая состояние браузера.
    :param playwright: Экземпляр Playwright из плагина pytest-playwright.
    :return: Страница с уже авторизованной сессией.
    """
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context(storage_state=BROWSER_STATE_FILE)

    # Передаем страницу в тест, после теста закрываем браузер
    yield context.new_page()
    browser.close()

import pytest
from playwright.sync_api import Page, Playwright

from pages.authentication.registration_page import RegistrationPage
from pages.dashboard.dashboard_page import DashboardPage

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

    registration_page = RegistrationPage(page=page)
    registration_page.visit(REGISTRATION_URL)
    registration_page.registration_form.fill(
        email="user.name@gmail.com",
        username="username",
        password="password"
    )
    registration_page.click_registration_button()

    # Ждем окончания регистрации, чтобы сохранить готовое состояние
    dashboard_page = DashboardPage(page=page)
    dashboard_page.dashboard_toolbar_view.check_visible()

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

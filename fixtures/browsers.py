import pytest
from _pytest.fixtures import SubRequest
from playwright.sync_api import Page, Playwright

from config import settings
from pages.authentication.registration_page import RegistrationPage
from pages.dashboard.dashboard_page import DashboardPage
from tools.playwright.pages import initialize_playwright_page
from tools.routes import AppRoute


@pytest.fixture(params=settings.browsers)
def chromium_page(request: SubRequest, playwright: Playwright) -> Page:
    """
    Открывает новую страницу браузера без авторизации.

    :param request: Объект pytest с названием теста и браузером.
    :param playwright: Экземпляр Playwright из плагина pytest-playwright.
    :return: Новая страница браузера.
    """
    yield from initialize_playwright_page(
        playwright,
        test_name=request.node.name,
        browser_type=request.param
    )


@pytest.fixture(scope="session")
def initialize_browser_state(playwright: Playwright) -> None:
    """
    Регистрирует нового пользователя и сохраняет состояние браузера.
    Выполняется один раз за тестовую сессию.

    :param playwright: Экземпляр Playwright из плагина pytest-playwright.
    """
    browser = playwright.chromium.launch(headless=settings.headless)
    context = browser.new_context(base_url=settings.get_base_url())
    page = context.new_page()

    registration_page = RegistrationPage(page=page)
    registration_page.visit(AppRoute.REGISTRATION)
    registration_page.registration_form.fill(
        email=settings.test_user.email,
        username=settings.test_user.username,
        password=settings.test_user.password
    )
    registration_page.click_registration_button()

    # Ждем окончания регистрации, чтобы сохранить готовое состояние
    dashboard_page = DashboardPage(page=page)
    dashboard_page.dashboard_toolbar_view.check_visible()

    context.storage_state(path=settings.browser_state_file)
    browser.close()


@pytest.fixture(params=settings.browsers)
def chromium_page_with_state(
        initialize_browser_state,
        request: SubRequest,
        playwright: Playwright
) -> Page:
    """
    Открывает новую страницу браузера с сохраненным состоянием.

    :param initialize_browser_state: Фикстура, сохраняющая состояние браузера.
    :param request: Объект pytest с названием теста и браузером.
    :param playwright: Экземпляр Playwright из плагина pytest-playwright.
    :return: Страница с уже авторизованной сессией.
    """
    yield from initialize_playwright_page(
        playwright,
        test_name=request.node.name,
        browser_type=request.param,
        storage_state=settings.browser_state_file
    )

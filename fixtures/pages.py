import pytest
from playwright.sync_api import Page

from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from pages.registration_page import RegistrationPage


@pytest.fixture
def login_page(chromium_page: Page) -> LoginPage:
    """
    Инициализирует страницу авторизации.

    :param chromium_page: Новая страница браузера.
    :return: Готовый к использованию LoginPage.
    """
    return LoginPage(page=chromium_page)


@pytest.fixture
def registration_page(chromium_page: Page) -> RegistrationPage:
    """
    Инициализирует страницу регистрации.

    :param chromium_page: Новая страница браузера.
    :return: Готовый к использованию RegistrationPage.
    """
    return RegistrationPage(page=chromium_page)


@pytest.fixture
def dashboard_page(chromium_page: Page) -> DashboardPage:
    """
    Инициализирует страницу Dashboard.

    :param chromium_page: Новая страница браузера.
    :return: Готовый к использованию DashboardPage.
    """
    return DashboardPage(page=chromium_page)

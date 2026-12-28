from typing import Pattern

import allure
from playwright.sync_api import Page, expect


class BasePage:
    """
    Базовая страница с общими методами для всех страниц.
    """

    def __init__(self, page: Page):
        """
        :param page: Страница браузера, с которой работает Page Object.
        """
        self.page = page

    def visit(self, url: str) -> None:
        """
        Открывает страницу по ссылке.

        :param url: Адрес страницы.
        """
        with allure.step(f'Opening the url "{url}"'):
            self.page.goto(url, wait_until="networkidle")

    def reload(self) -> None:
        """
        Перезагружает страницу.
        """
        with allure.step(f'Reloading page with url "{self.page.url}"'):
            self.page.reload(wait_until="domcontentloaded")

    def check_current_url(self, expected_url: Pattern[str]) -> None:
        """
        Проверяет, что текущий адрес страницы соответствует шаблону.

        :param expected_url: Регулярное выражение для адреса страницы.
        """
        with allure.step(
                'Checking that current url matches pattern '
                f'"{expected_url.pattern}"'
        ):
            expect(self.page).to_have_url(expected_url)

from typing import Pattern

import allure
from playwright.sync_api import Page, expect

from tools.logger import get_logger

logger = get_logger("BASE_COMPONENT")


class BaseComponent:
    """
    Базовый компонент с общими методами для всех компонентов.
    """

    def __init__(self, page: Page):
        """
        :param page: Страница браузера, на которой находится компонент.
        """
        self.page = page

    def check_current_url(self, expected_url: Pattern[str]) -> None:
        """
        Проверяет, что текущий адрес страницы соответствует шаблону.

        :param expected_url: Регулярное выражение для адреса страницы.
        """
        step = (
            'Checking that current url matches pattern '
            f'"{expected_url.pattern}"'
        )
        with allure.step(step):
            logger.info(step)
            expect(self.page).to_have_url(expected_url)

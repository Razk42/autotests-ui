from typing import Pattern

from playwright.sync_api import Page, expect

from components.base_component import BaseComponent


class SidebarListItemComponent(BaseComponent):
    """
    Пункт бокового меню: иконка, заголовок и кнопка.
    """

    def __init__(self, page: Page, identifier: str):
        """
        :param page: Страница браузера, на которой находится компонент.
        :param identifier: Идентификатор пункта меню, например "dashboard".
        """
        super().__init__(page)

        self.icon = page.get_by_test_id(f"{identifier}-drawer-list-item-icon")
        self.title = page.get_by_test_id(
            f"{identifier}-drawer-list-item-title-text"
        )
        self.button = page.get_by_test_id(
            f"{identifier}-drawer-list-item-button"
        )

    def check_visible(self, title: str) -> None:
        """
        Проверяет отображение пункта меню.

        :param title: Ожидаемый заголовок пункта меню.
        """
        expect(self.icon).to_be_visible()

        expect(self.title).to_be_visible()
        expect(self.title).to_have_text(title)

        expect(self.button).to_be_visible()

    def navigate(self, expected_url: Pattern[str]) -> None:
        """
        Нажимает на пункт меню и проверяет переход на нужную страницу.

        :param expected_url: Регулярное выражение для адреса страницы.
        """
        self.button.click()
        self.check_current_url(expected_url)

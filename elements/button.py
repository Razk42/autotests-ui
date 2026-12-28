from playwright.sync_api import expect

from elements.base_element import BaseElement


class Button(BaseElement):
    """
    Кнопка.
    """

    def check_enabled(self, **kwargs) -> None:
        """
        Проверяет, что кнопка доступна для нажатия.

        :param kwargs: Значения для шаблона локатора.
        """
        locator = self.get_locator(**kwargs)
        expect(locator).to_be_enabled()

    def check_disabled(self, **kwargs) -> None:
        """
        Проверяет, что кнопка недоступна для нажатия.

        :param kwargs: Значения для шаблона локатора.
        """
        locator = self.get_locator(**kwargs)
        expect(locator).to_be_disabled()

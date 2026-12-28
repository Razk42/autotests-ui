from playwright.sync_api import Locator, expect

from elements.base_element import BaseElement


class Textarea(BaseElement):
    """
    Многострочное поле ввода.
    """

    def get_locator(self, **kwargs) -> Locator:
        """
        Находит тег textarea внутри элемента с нужным data-testid.

        :param kwargs: Значения для шаблона локатора.
        :return: Локатор поля.
        """
        return super().get_locator(**kwargs).locator("textarea").first

    def fill(self, value: str, **kwargs) -> None:
        """
        Заполняет поле.

        :param value: Значение, которое нужно ввести.
        :param kwargs: Значения для шаблона локатора.
        """
        locator = self.get_locator(**kwargs)
        locator.fill(value)

    def check_have_value(self, value: str, **kwargs) -> None:
        """
        Проверяет значение поля.

        :param value: Ожидаемое значение.
        :param kwargs: Значения для шаблона локатора.
        """
        locator = self.get_locator(**kwargs)
        expect(locator).to_have_value(value)

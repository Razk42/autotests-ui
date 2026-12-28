import allure
from playwright.sync_api import Locator, expect

from elements.base_element import BaseElement


class Textarea(BaseElement):
    """
    Многострочное поле ввода.
    """

    @property
    def type_of(self) -> str:
        """
        :return: Тип элемента для шагов в Allure отчете.
        """
        return "textarea"

    def get_locator(self, nth: int = 0, **kwargs) -> Locator:
        """
        Находит тег textarea внутри элемента с нужным data-testid.

        :param nth: Индекс элемента среди найденных на странице.
        :param kwargs: Значения для шаблона локатора.
        :return: Локатор поля.
        """
        return super().get_locator(nth, **kwargs).locator("textarea").first

    def fill(self, value: str, nth: int = 0, **kwargs) -> None:
        """
        Заполняет поле.

        :param value: Значение, которое нужно ввести.
        :param nth: Индекс элемента среди найденных на странице.
        :param kwargs: Значения для шаблона локатора.
        """
        with allure.step(
                f'Fill {self.type_of} "{self.name}" '
                f'to value "{value}"'
        ):
            locator = self.get_locator(nth, **kwargs)
            locator.fill(value)

    def check_have_value(self, value: str, nth: int = 0, **kwargs) -> None:
        """
        Проверяет значение поля.

        :param value: Ожидаемое значение.
        :param nth: Индекс элемента среди найденных на странице.
        :param kwargs: Значения для шаблона локатора.
        """
        with allure.step(
                f'Checking that {self.type_of} "{self.name}" '
                f'has a value "{value}"'
        ):
            locator = self.get_locator(nth, **kwargs)
            expect(locator).to_have_value(value)

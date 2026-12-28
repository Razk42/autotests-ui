import allure
from playwright.sync_api import expect

from elements.base_element import BaseElement


class Button(BaseElement):
    """
    Кнопка.
    """

    @property
    def type_of(self) -> str:
        """
        :return: Тип элемента для шагов в Allure отчете.
        """
        return "button"

    def check_enabled(self, nth: int = 0, **kwargs) -> None:
        """
        Проверяет, что кнопка доступна для нажатия.

        :param nth: Индекс элемента среди найденных на странице.
        :param kwargs: Значения для шаблона локатора.
        """
        with allure.step(
                f'Checking that {self.type_of} "{self.name}" '
                'is enabled'
        ):
            locator = self.get_locator(nth, **kwargs)
            expect(locator).to_be_enabled()

    def check_disabled(self, nth: int = 0, **kwargs) -> None:
        """
        Проверяет, что кнопка недоступна для нажатия.

        :param nth: Индекс элемента среди найденных на странице.
        :param kwargs: Значения для шаблона локатора.
        """
        with allure.step(
                f'Checking that {self.type_of} "{self.name}" '
                'is disabled'
        ):
            locator = self.get_locator(nth, **kwargs)
            expect(locator).to_be_disabled()

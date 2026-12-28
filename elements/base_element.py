import allure
from playwright.sync_api import Locator, Page, expect
from ui_coverage_tool import ActionType, SelectorType

from elements.ui_coverage import tracker
from tools.logger import get_logger

logger = get_logger("BASE_ELEMENT")


class BaseElement:
    """
    Базовый элемент с общими методами для всех элементов страницы.
    """

    def __init__(self, page: Page, locator: str, name: str):
        """
        :param page: Страница браузера, на которой находится элемент.
        :param locator: Значение data-testid, может быть шаблоном,
            например "exercise-{index}-title".
        :param name: Человекочитаемое название элемента.
        """
        self.page = page
        self.name = name
        self.locator = locator

    @property
    def type_of(self) -> str:
        """
        :return: Тип элемента для шагов в Allure отчете.
        """
        return "base element"

    def get_locator(self, nth: int = 0, **kwargs) -> Locator:
        """
        Находит элемент, подставляя значения в шаблон локатора.

        :param nth: Индекс элемента среди найденных на странице.
        :param kwargs: Значения для шаблона локатора, например index=0.
        :return: Локатор элемента.
        """
        locator = self.locator.format(**kwargs)
        step = (
            f'Getting locator with "data-testid={locator}" '
            f'at index "{nth}"'
        )
        with allure.step(step):
            logger.info(step)
            return self.page.get_by_test_id(locator).nth(nth)

    def get_raw_locator(self, nth: int = 0, **kwargs) -> str:
        """
        Формирует XPath элемента для отчета о покрытии.
        Playwright не отдает исходный селектор, поэтому собираем его сами.

        :param nth: Индекс элемента среди найденных на странице.
        :param kwargs: Значения для шаблона локатора.
        :return: XPath элемента в виде строки.
        """
        locator = self.locator.format(**kwargs)
        # В XPath нумерация начинается с 1
        return f"//*[@data-testid='{locator}'][{nth + 1}]"

    def track_coverage(
            self,
            action_type: ActionType,
            nth: int = 0,
            **kwargs
    ) -> None:
        """
        Сохраняет действие с элементом в покрытие.

        :param action_type: Тип действия, например клик или проверка текста.
        :param nth: Индекс элемента среди найденных на странице.
        :param kwargs: Значения для шаблона локатора.
        """
        tracker.track_coverage(
            selector=self.get_raw_locator(nth, **kwargs),
            action_type=action_type,
            selector_type=SelectorType.XPATH
        )

    def click(self, nth: int = 0, **kwargs) -> None:
        """
        Нажимает на элемент.

        :param nth: Индекс элемента среди найденных на странице.
        :param kwargs: Значения для шаблона локатора.
        """
        step = f'Clicking {self.type_of} "{self.name}"'
        with allure.step(step):
            locator = self.get_locator(nth, **kwargs)
            logger.info(step)
            locator.click()

        self.track_coverage(ActionType.CLICK, nth, **kwargs)

    def check_visible(self, nth: int = 0, **kwargs) -> None:
        """
        Проверяет, что элемент отображается на странице.

        :param nth: Индекс элемента среди найденных на странице.
        :param kwargs: Значения для шаблона локатора.
        """
        step = (
            f'Checking that {self.type_of} "{self.name}" '
            'is visible'
        )
        with allure.step(step):
            locator = self.get_locator(nth, **kwargs)
            logger.info(step)
            expect(locator).to_be_visible()

        self.track_coverage(ActionType.VISIBLE, nth, **kwargs)

    def check_have_text(self, text: str, nth: int = 0, **kwargs) -> None:
        """
        Проверяет текст элемента.

        :param text: Ожидаемый текст.
        :param nth: Индекс элемента среди найденных на странице.
        :param kwargs: Значения для шаблона локатора.
        """
        step = (
            f'Checking that {self.type_of} "{self.name}" '
            f'has text "{text}"'
        )
        with allure.step(step):
            locator = self.get_locator(nth, **kwargs)
            logger.info(step)
            expect(locator).to_have_text(text)

        self.track_coverage(ActionType.TEXT, nth, **kwargs)

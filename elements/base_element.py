from playwright.sync_api import Locator, Page, expect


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

    def get_locator(self, nth: int = 0, **kwargs) -> Locator:
        """
        Находит элемент, подставляя значения в шаблон локатора.

        :param nth: Индекс элемента среди найденных на странице.
        :param kwargs: Значения для шаблона локатора, например index=0.
        :return: Локатор элемента.
        """
        locator = self.locator.format(**kwargs)
        return self.page.get_by_test_id(locator).nth(nth)

    def click(self, nth: int = 0, **kwargs) -> None:
        """
        Нажимает на элемент.

        :param nth: Индекс элемента среди найденных на странице.
        :param kwargs: Значения для шаблона локатора.
        """
        locator = self.get_locator(nth, **kwargs)
        locator.click()

    def check_visible(self, nth: int = 0, **kwargs) -> None:
        """
        Проверяет, что элемент отображается на странице.

        :param nth: Индекс элемента среди найденных на странице.
        :param kwargs: Значения для шаблона локатора.
        """
        locator = self.get_locator(nth, **kwargs)
        expect(locator).to_be_visible()

    def check_have_text(self, text: str, nth: int = 0, **kwargs) -> None:
        """
        Проверяет текст элемента.

        :param text: Ожидаемый текст.
        :param nth: Индекс элемента среди найденных на странице.
        :param kwargs: Значения для шаблона локатора.
        """
        locator = self.get_locator(nth, **kwargs)
        expect(locator).to_have_text(text)

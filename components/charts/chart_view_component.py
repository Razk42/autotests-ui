from playwright.sync_api import Page, expect

from components.base_component import BaseComponent


class ChartViewComponent(BaseComponent):
    """
    График с заголовком на странице Dashboard.
    """

    def __init__(self, page: Page, identifier: str, chart_type: str):
        """
        :param page: Страница браузера, на которой находится компонент.
        :param identifier: Идентификатор графика, например "students".
        :param chart_type: Тип графика: bar, line, pie или scatter.
        """
        super().__init__(page)

        self.title = page.get_by_test_id(f"{identifier}-widget-title-text")
        self.chart = page.get_by_test_id(f"{identifier}-{chart_type}-chart")

    def check_visible(self, title: str) -> None:
        """
        Проверяет отображение графика и его заголовка.

        :param title: Ожидаемый заголовок графика.
        """
        expect(self.title).to_be_visible()
        expect(self.title).to_have_text(title)

        expect(self.chart).to_be_visible()

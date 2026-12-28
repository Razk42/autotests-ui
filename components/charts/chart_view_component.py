import allure
from playwright.sync_api import Page

from components.base_component import BaseComponent
from elements.image import Image
from elements.text import Text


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

        self.title = Text(
            page,
            f"{identifier}-widget-title-text",
            "Title"
        )
        self.chart = Image(
            page,
            f"{identifier}-{chart_type}-chart",
            "Chart"
        )

    @allure.step('Check visible chart view "{title}"')
    def check_visible(self, title: str) -> None:
        """
        Проверяет отображение графика и его заголовка.

        :param title: Ожидаемый заголовок графика.
        """
        self.title.check_visible()
        self.title.check_have_text(title)

        self.chart.check_visible()

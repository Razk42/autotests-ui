from playwright.sync_api import Page, expect

from components.base_component import BaseComponent
from components.courses.course_view_menu_component import (
    CourseViewMenuComponent,
)


class CourseViewComponent(BaseComponent):
    """
    Карточка курса.
    """

    def __init__(self, page: Page):
        """
        :param page: Страница браузера, на которой находится компонент.
        """
        super().__init__(page)

        self.menu = CourseViewMenuComponent(page)

        self.title = page.get_by_test_id("course-widget-title-text")
        self.image = page.get_by_test_id("course-preview-image")
        self.max_score_text = page.get_by_test_id(
            "course-max-score-info-row-view-text"
        )
        self.min_score_text = page.get_by_test_id(
            "course-min-score-info-row-view-text"
        )
        self.estimated_time_text = page.get_by_test_id(
            "course-estimated-time-info-row-view-text"
        )

    def check_visible(
            self,
            index: int,
            title: str,
            max_score: str,
            min_score: str,
            estimated_time: str
    ) -> None:
        """
        Проверяет отображение и данные карточки курса.

        :param index: Индекс карточки в списке курсов.
        :param title: Ожидаемое название курса.
        :param max_score: Ожидаемый максимальный балл.
        :param min_score: Ожидаемый минимальный балл.
        :param estimated_time: Ожидаемое время прохождения курса.
        """
        expect(self.image.nth(index)).to_be_visible()

        expect(self.title.nth(index)).to_be_visible()
        expect(self.title.nth(index)).to_have_text(title)

        expect(self.max_score_text.nth(index)).to_be_visible()
        expect(self.max_score_text.nth(index)).to_have_text(
            f"Max score: {max_score}"
        )

        expect(self.min_score_text.nth(index)).to_be_visible()
        expect(self.min_score_text.nth(index)).to_have_text(
            f"Min score: {min_score}"
        )

        expect(self.estimated_time_text.nth(index)).to_be_visible()
        expect(self.estimated_time_text.nth(index)).to_have_text(
            f"Estimated time: {estimated_time}"
        )

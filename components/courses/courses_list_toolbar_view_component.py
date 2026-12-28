import re

from playwright.sync_api import Page, expect

from components.base_component import BaseComponent


class CoursesListToolbarViewComponent(BaseComponent):
    """
    Панель управления на странице со списком курсов.
    """

    def __init__(self, page: Page):
        """
        :param page: Страница браузера, на которой находится компонент.
        """
        super().__init__(page)

        self.title = page.get_by_test_id("courses-list-toolbar-title-text")
        self.create_course_button = page.get_by_test_id(
            "courses-list-toolbar-create-course-button"
        )

    def check_visible(self) -> None:
        """
        Проверяет отображение заголовка и кнопки создания курса.
        """
        expect(self.title).to_be_visible()
        expect(self.title).to_have_text("Courses")

        expect(self.create_course_button).to_be_visible()

    def click_create_course_button(self) -> None:
        """
        Нажимает на кнопку создания курса и проверяет переход.
        """
        self.create_course_button.click()
        self.check_current_url(re.compile(r".*/#/courses/create"))

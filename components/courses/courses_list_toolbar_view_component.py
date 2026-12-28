import re

import allure
from playwright.sync_api import Page

from components.base_component import BaseComponent
from elements.button import Button
from elements.text import Text


class CoursesListToolbarViewComponent(BaseComponent):
    """
    Панель управления на странице со списком курсов.
    """

    def __init__(self, page: Page):
        """
        :param page: Страница браузера, на которой находится компонент.
        """
        super().__init__(page)

        self.title = Text(
            page,
            "courses-list-toolbar-title-text",
            "Title"
        )
        self.create_course_button = Button(
            page,
            "courses-list-toolbar-create-course-button",
            "Create course"
        )

    @allure.step("Check visible courses list toolbar view")
    def check_visible(self) -> None:
        """
        Проверяет отображение заголовка и кнопки создания курса.
        """
        self.title.check_visible()
        self.title.check_have_text("Courses")

        self.create_course_button.check_visible()

    def click_create_course_button(self) -> None:
        """
        Нажимает на кнопку создания курса и проверяет переход.
        """
        self.create_course_button.click()
        self.check_current_url(re.compile(r".*/#/courses/create"))

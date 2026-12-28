import allure
from playwright.sync_api import Page

from components.base_component import BaseComponent
from elements.button import Button
from elements.text import Text


class CreateCourseToolbarViewComponent(BaseComponent):
    """
    Панель управления на странице создания курса.
    """

    def __init__(self, page: Page):
        """
        :param page: Страница браузера, на которой находится компонент.
        """
        super().__init__(page)

        self.title = Text(
            page,
            "create-course-toolbar-title-text",
            "Title"
        )
        self.create_course_button = Button(
            page,
            "create-course-toolbar-create-course-button",
            "Create course"
        )

    @allure.step(
        'Check visible create course toolbar view, create course '
        'button disabled: "{is_create_course_disabled}"'
    )
    def check_visible(self, is_create_course_disabled: bool = True) -> None:
        """
        Проверяет отображение панели и доступность кнопки создания курса.

        :param is_create_course_disabled: Должна ли кнопка быть недоступна.
        """
        self.title.check_visible()
        self.title.check_have_text("Create course")

        self.create_course_button.check_visible()

        if is_create_course_disabled:
            self.create_course_button.check_disabled()
        else:
            self.create_course_button.check_enabled()

    def click_create_course_button(self) -> None:
        """
        Нажимает на кнопку создания курса.
        """
        self.create_course_button.click()

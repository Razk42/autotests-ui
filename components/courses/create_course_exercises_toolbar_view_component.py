from playwright.sync_api import Page, expect

from components.base_component import BaseComponent


class CreateCourseExercisesToolbarViewComponent(BaseComponent):
    """
    Панель управления заданиями на странице создания курса.
    """

    def __init__(self, page: Page):
        """
        :param page: Страница браузера, на которой находится компонент.
        """
        super().__init__(page)

        self.title = page.get_by_test_id(
            "create-course-exercises-box-toolbar-title-text"
        )
        self.create_exercise_button = page.get_by_test_id(
            "create-course-exercises-box-toolbar-create-exercise-button"
        )

    def check_visible(self) -> None:
        """
        Проверяет отображение заголовка и кнопки создания задания.
        """
        expect(self.title).to_be_visible()
        expect(self.title).to_have_text("Exercises")

        expect(self.create_exercise_button).to_be_visible()

    def click_create_exercise_button(self) -> None:
        """
        Нажимает на кнопку создания задания.
        """
        self.create_exercise_button.click()

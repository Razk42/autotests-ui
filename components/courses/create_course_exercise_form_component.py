import allure
from playwright.sync_api import Page

from components.base_component import BaseComponent
from elements.button import Button
from elements.input import Input
from elements.text import Text


class CreateCourseExerciseFormComponent(BaseComponent):
    """
    Форма создания задания.
    """

    def __init__(self, page: Page):
        """
        :param page: Страница браузера, на которой находится компонент.
        """
        super().__init__(page)

        # Вместо {index} подставляется индекс задания при вызове методов
        self.delete_exercise_button = Button(
            page,
            "create-course-exercise-{index}-box-toolbar-"
            "delete-exercise-button",
            "Delete exercise"
        )
        self.subtitle = Text(
            page,
            "create-course-exercise-{index}-box-toolbar-subtitle-text",
            "Exercise subtitle"
        )
        self.title_input = Input(
            page,
            "create-course-exercise-form-title-{index}-input",
            "Title"
        )
        self.description_input = Input(
            page,
            "create-course-exercise-form-description-{index}-input",
            "Description"
        )

    def click_delete_exercise_button(self, index: int) -> None:
        """
        Нажимает на кнопку удаления задания.

        :param index: Индекс задания в списке заданий.
        """
        self.delete_exercise_button.click(index=index)

    @allure.step(
        'Check visible create course exercise form '
        'at index "{index}"'
    )
    def check_visible(self, index: int, title: str, description: str) -> None:
        """
        Проверяет отображение и значения полей формы.

        :param index: Индекс задания в списке заданий.
        :param title: Название задания.
        :param description: Описание задания.
        """
        self.subtitle.check_visible(index=index)
        self.subtitle.check_have_text(f"#{index + 1} Exercise", index=index)

        self.title_input.check_visible(index=index)
        self.title_input.check_have_value(title, index=index)

        self.description_input.check_visible(index=index)
        self.description_input.check_have_value(description, index=index)

    @allure.step('Fill create course exercise form at index "{index}"')
    def fill(self, index: int, title: str, description: str) -> None:
        """
        Заполняет форму задания и проверяет введенные значения.

        :param index: Индекс задания в списке заданий.
        :param title: Название задания.
        :param description: Описание задания.
        """
        self.title_input.fill(title, index=index)
        self.title_input.check_have_value(title, index=index)

        self.description_input.fill(description, index=index)
        self.description_input.check_have_value(description, index=index)

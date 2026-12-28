import allure
from playwright.sync_api import Page

from components.base_component import BaseComponent
from elements.button import Button


class CourseViewMenuComponent(BaseComponent):
    """
    Меню карточки курса.
    """

    def __init__(self, page: Page):
        """
        :param page: Страница браузера, на которой находится компонент.
        """
        super().__init__(page)

        self.menu_button = Button(
            page,
            "course-view-menu-button",
            "Menu"
        )
        self.edit_menu_item = Button(
            page,
            "course-view-edit-menu-item",
            "Edit"
        )
        self.delete_menu_item = Button(
            page,
            "course-view-delete-menu-item",
            "Delete"
        )

    @allure.step('Open course menu at index "{index}" and click edit')
    def click_edit(self, index: int) -> None:
        """
        Открывает меню и нажимает на кнопку редактирования курса.

        :param index: Индекс карточки в списке курсов.
        """
        self.menu_button.click(nth=index)

        # На странице открыто только одно меню, поэтому индекс не нужен
        self.edit_menu_item.check_visible()
        self.edit_menu_item.click()

    @allure.step('Open course menu at index "{index}" and click delete')
    def click_delete(self, index: int) -> None:
        """
        Открывает меню и нажимает на кнопку удаления курса.

        :param index: Индекс карточки в списке курсов.
        """
        self.menu_button.click(nth=index)

        # На странице открыто только одно меню, поэтому индекс не нужен
        self.delete_menu_item.check_visible()
        self.delete_menu_item.click()

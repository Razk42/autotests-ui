import re

from playwright.sync_api import Page

from components.base_component import BaseComponent
from components.navigation.sidebar_list_item_component import (
    SidebarListItemComponent,
)


class SidebarComponent(BaseComponent):
    """
    Боковое меню приложения.
    """

    def __init__(self, page: Page):
        """
        :param page: Страница браузера, на которой находится компонент.
        """
        super().__init__(page)

        self.logout_list_item = SidebarListItemComponent(page, "logout")
        self.courses_list_item = SidebarListItemComponent(page, "courses")
        self.dashboard_list_item = SidebarListItemComponent(page, "dashboard")

    def check_visible(self) -> None:
        """
        Проверяет отображение всех пунктов меню.
        """
        self.logout_list_item.check_visible("Logout")
        self.courses_list_item.check_visible("Courses")
        self.dashboard_list_item.check_visible("Dashboard")

    def click_logout(self) -> None:
        """
        Нажимает на "Logout" и проверяет переход на страницу авторизации.
        """
        self.logout_list_item.navigate(re.compile(r".*/#/auth/login"))

    def click_courses(self) -> None:
        """
        Нажимает на "Courses" и проверяет переход к списку курсов.
        """
        self.courses_list_item.navigate(re.compile(r".*/#/courses"))

    def click_dashboard(self) -> None:
        """
        Нажимает на "Dashboard" и проверяет переход на Dashboard.
        """
        self.dashboard_list_item.navigate(re.compile(r".*/#/dashboard"))

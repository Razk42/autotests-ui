from enum import Enum


class AppRoute(str, Enum):
    """
    Адреса страниц приложения относительно base_url.
    """
    LOGIN = "./#/auth/login"
    REGISTRATION = "./#/auth/registration"
    DASHBOARD = "./#/dashboard"
    COURSES = "./#/courses"
    COURSES_CREATE = "./#/courses/create"

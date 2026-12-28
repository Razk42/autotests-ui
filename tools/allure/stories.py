from enum import Enum


class AllureStory(str, Enum):
    """
    Пользовательские сценарии внутри функциональных блоков.
    """
    COURSES = "Courses"
    DASHBOARD = "Dashboard"
    REGISTRATION = "Registration"
    AUTHORIZATION = "Authorization"

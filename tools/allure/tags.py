from enum import Enum


class AllureTag(str, Enum):
    """
    Теги для фильтрации автотестов в Allure отчете.
    """
    COURSES = "COURSES"
    DASHBOARD = "DASHBOARD"
    REGRESSION = "REGRESSION"
    USER_LOGIN = "USER_LOGIN"
    NAVIGATION = "NAVIGATION"
    REGISTRATION = "REGISTRATION"
    AUTHORIZATION = "AUTHORIZATION"

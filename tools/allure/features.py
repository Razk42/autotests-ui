from enum import Enum


class AllureFeature(str, Enum):
    """
    Функциональные блоки системы.
    """
    COURSES = "Courses"
    DASHBOARD = "Dashboard"
    AUTHENTICATION = "Authentication"

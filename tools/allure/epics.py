from enum import Enum


class AllureEpic(str, Enum):
    """
    Крупные части продукта.
    """
    LMS = "LMS system"
    STUDENT = "Student system"
    ADMINISTRATION = "Administration system"

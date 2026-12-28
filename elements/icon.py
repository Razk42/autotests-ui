from elements.base_element import BaseElement


class Icon(BaseElement):
    """
    Иконка.
    """

    @property
    def type_of(self) -> str:
        """
        :return: Тип элемента для шагов в Allure отчете.
        """
        return "icon"

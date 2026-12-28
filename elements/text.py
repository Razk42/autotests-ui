from elements.base_element import BaseElement


class Text(BaseElement):
    """
    Текстовый блок.
    """

    @property
    def type_of(self) -> str:
        """
        :return: Тип элемента для шагов в Allure отчете.
        """
        return "text"

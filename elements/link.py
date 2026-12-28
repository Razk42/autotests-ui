from elements.base_element import BaseElement


class Link(BaseElement):
    """
    Ссылка.
    """

    @property
    def type_of(self) -> str:
        """
        :return: Тип элемента для шагов в Allure отчете.
        """
        return "link"

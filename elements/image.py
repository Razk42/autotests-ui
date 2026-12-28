from elements.base_element import BaseElement


class Image(BaseElement):
    """
    Изображение.
    """

    @property
    def type_of(self) -> str:
        """
        :return: Тип элемента для шагов в Allure отчете.
        """
        return "image"

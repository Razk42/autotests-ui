from elements.base_element import BaseElement


class FileInput(BaseElement):
    """
    Поле загрузки файла.
    """

    def set_input_files(self, file: str, nth: int = 0, **kwargs) -> None:
        """
        Загружает файл.

        :param file: Путь к файлу.
        :param nth: Индекс элемента среди найденных на странице.
        :param kwargs: Значения для шаблона локатора.
        """
        locator = self.get_locator(nth, **kwargs)
        locator.set_input_files(file)

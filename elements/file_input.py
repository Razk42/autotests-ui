from elements.base_element import BaseElement


class FileInput(BaseElement):
    """
    Поле загрузки файла.
    """

    def set_input_files(self, file: str, **kwargs) -> None:
        """
        Загружает файл.

        :param file: Путь к файлу.
        :param kwargs: Значения для шаблона локатора.
        """
        locator = self.get_locator(**kwargs)
        locator.set_input_files(file)

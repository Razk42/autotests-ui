from pathlib import Path

import allure

from elements.base_element import BaseElement


class FileInput(BaseElement):
    """
    Поле загрузки файла.
    """

    @property
    def type_of(self) -> str:
        """
        :return: Тип элемента для шагов в Allure отчете.
        """
        return "file input"

    def set_input_files(
            self,
            file: str | Path,
            nth: int = 0,
            **kwargs
    ) -> None:
        """
        Загружает файл.

        :param file: Путь к файлу.
        :param nth: Индекс элемента среди найденных на странице.
        :param kwargs: Значения для шаблона локатора.
        """
        with allure.step(
                f'Set file "{file}" '
                f'to the {self.type_of} "{self.name}"'
        ):
            locator = self.get_locator(nth, **kwargs)
            locator.set_input_files(file)

from playwright.sync_api import Page, expect

from components.base_component import BaseComponent


class EmptyViewComponent(BaseComponent):
    """
    Блок, который отображается при отсутствии данных.
    """

    def __init__(self, page: Page, identifier: str):
        """
        :param page: Страница браузера, на которой находится компонент.
        :param identifier: Идентификатор компонента, например "courses-list".
        """
        super().__init__(page)

        self.icon = page.get_by_test_id(f"{identifier}-empty-view-icon")
        self.title = page.get_by_test_id(f"{identifier}-empty-view-title-text")
        self.description = page.get_by_test_id(
            f"{identifier}-empty-view-description-text"
        )

    def check_visible(self, title: str, description: str) -> None:
        """
        Проверяет отображение иконки, заголовка и описания.

        :param title: Ожидаемый заголовок блока.
        :param description: Ожидаемое описание блока.
        """
        expect(self.icon).to_be_visible()

        expect(self.title).to_be_visible()
        expect(self.title).to_have_text(title)

        expect(self.description).to_be_visible()
        expect(self.description).to_have_text(description)

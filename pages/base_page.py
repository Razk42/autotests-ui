from playwright.sync_api import Page


class BasePage:
    """
    Базовая страница с общими методами для всех страниц.
    """

    def __init__(self, page: Page):
        """
        :param page: Страница браузера, с которой работает Page Object.
        """
        self.page = page

    def visit(self, url: str) -> None:
        """
        Открывает страницу по ссылке.

        :param url: Адрес страницы.
        """
        self.page.goto(url, wait_until="networkidle")

    def reload(self) -> None:
        """
        Перезагружает страницу.
        """
        self.page.reload(wait_until="domcontentloaded")

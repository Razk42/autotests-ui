from playwright.sync_api import Page


def mock_static_resources(page: Page) -> None:
    """
    Отключает загрузку иконок, картинок, шрифтов, аудио и видео.

    :param page: Страница браузера.
    """
    page.route(
        "**/*.{ico,png,jpg,webp,mp3,mp4,woff,woff2}",
        lambda route: route.abort()
    )

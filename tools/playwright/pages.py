from pathlib import Path

import allure
from playwright.sync_api import Page, Playwright

from config import Browser, settings
from tools.playwright.mocks import mock_static_resources


def initialize_playwright_page(
        playwright: Playwright,
        test_name: str,
        browser_type: Browser,
        storage_state: str | Path | None = None
) -> Page:
    """
    Открывает новую страницу браузера с записью трейсинга и видео.
    После теста прикрепляет трейсинг и видео к Allure отчету.

    :param playwright: Экземпляр Playwright из плагина pytest-playwright.
    :param test_name: Название теста, используется в имени файла трейсинга.
    :param browser_type: Браузер, в котором запускается тест.
    :param storage_state: Файл с сохраненным состоянием браузера.
    :return: Новая страница браузера.
    """
    browser = playwright[browser_type].launch(headless=settings.headless)
    context = browser.new_context(
        base_url=settings.get_base_url(),
        storage_state=storage_state,
        record_video_dir=settings.videos_dir
    )
    context.tracing.start(screenshots=True, snapshots=True, sources=True)
    page = context.new_page()
    # Отключаем загрузку статических ресурсов, чтобы тесты шли быстрее
    mock_static_resources(page)

    # Передаем страницу в тест, после теста сохраняем трейсинг
    yield page

    tracing_file = settings.tracing_dir.joinpath(f"{test_name}.zip")
    context.tracing.stop(path=tracing_file)
    browser.close()

    allure.attach.file(tracing_file, name="trace", extension="zip")
    allure.attach.file(
        page.video.path(),
        name="video",
        attachment_type=allure.attachment_type.WEBM
    )

from enum import Enum
from typing import Self

from pydantic import BaseModel, DirectoryPath, EmailStr, FilePath, HttpUrl
from pydantic_settings import BaseSettings, SettingsConfigDict


class Browser(str, Enum):
    """
    Браузеры, в которых можно запускать автотесты.
    """
    WEBKIT = "webkit"
    FIREFOX = "firefox"
    CHROMIUM = "chromium"


class TestUser(BaseModel):
    """
    Данные тестового пользователя.
    """
    email: EmailStr
    username: str
    password: str


class TestData(BaseModel):
    """
    Пути к тестовым файлам.
    """
    image_png_file: FilePath


class Settings(BaseSettings):
    """
    Настройки автотестов. Значения берутся из файла .env.
    """
    model_config = SettingsConfigDict(
        extra="allow",  # Разрешаем в .env настройки ui-coverage-tool
        env_file=".env",
        env_file_encoding="utf-8",
        env_nested_delimiter="."
    )

    app_url: HttpUrl
    headless: bool
    browsers: list[Browser]
    test_user: TestUser
    test_data: TestData
    videos_dir: DirectoryPath
    tracing_dir: DirectoryPath
    allure_results_dir: DirectoryPath
    browser_state_file: FilePath

    def get_base_url(self) -> str:
        """
        Возвращает базовый адрес приложения для Playwright.

        :return: Адрес приложения со слешем на конце.
        """
        return f"{self.app_url}/"

    @classmethod
    def initialize(cls) -> Self:
        """
        Создает нужные папки и файлы и загружает настройки.

        :return: Готовый к использованию объект настроек.
        """
        videos_dir = DirectoryPath("./videos")
        tracing_dir = DirectoryPath("./tracing")
        allure_results_dir = DirectoryPath("./allure-results")
        browser_state_file = FilePath("browser-state.json")

        # Если папка или файл уже существуют, ничего не делаем
        videos_dir.mkdir(exist_ok=True)
        tracing_dir.mkdir(exist_ok=True)
        allure_results_dir.mkdir(exist_ok=True)
        browser_state_file.touch(exist_ok=True)

        return cls(
            videos_dir=videos_dir,
            tracing_dir=tracing_dir,
            allure_results_dir=allure_results_dir,
            browser_state_file=browser_state_file
        )


settings = Settings.initialize()

import pytest

from tools.allure.environment import create_allure_environment_file


@pytest.fixture(scope="session", autouse=True)
def save_allure_environment_file() -> None:
    """
    Сохраняет данные об окружении для Allure после всех автотестов.
    """
    yield
    create_allure_environment_file()

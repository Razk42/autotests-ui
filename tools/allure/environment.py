import platform
import sys

from config import settings


def create_allure_environment_file() -> None:
    """
    Создает файл environment.properties с данными об окружении.
    Allure показывает их в отчете в разделе Environment.
    """
    # Настройки автотестов в формате ключ=значение
    items = [f"{key}={value}" for key, value in settings.model_dump().items()]
    # Операционная система и версия Python
    items.append(f"os_info={platform.system()}, {platform.release()}")
    items.append(f"python_version={sys.version}")

    properties = "\n".join(items)
    file_path = settings.allure_results_dir.joinpath("environment.properties")

    with open(file_path, "w+") as file:
        file.write(properties)

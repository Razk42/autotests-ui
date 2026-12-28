import logging


def get_logger(name: str) -> logging.Logger:
    """
    Создает логгер, который выводит сообщения в консоль.

    :param name: Название логгера, например "BASE_ELEMENT".
    :return: Настроенный логгер.
    """
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    # Обработчик выводит в консоль все сообщения от DEBUG и выше
    handler = logging.StreamHandler()
    handler.setLevel(logging.DEBUG)

    # Формат сообщения: время, название логгера, уровень и текст
    formatter = logging.Formatter(
        "%(asctime)s | %(name)s | %(levelname)s | %(message)s"
    )
    handler.setFormatter(formatter)
    logger.addHandler(handler)

    return logger

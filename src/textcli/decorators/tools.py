"""Вспомогательные декораторы для функций приложения."""

import logging
import time
from functools import wraps
from typing import Callable, ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")

logger = logging.getLogger("textcli")

def log_calls(
    function: Callable[P, R]
) -> Callable[P, R]:
    """Записывает информацию о вызове функции в журнал."""

    function
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        """Выполняет функцию и записывает её имя в журнал."""

        logger.info("Вызвана функция: %s", function.__name__)
        return function(*args, **kwargs)

    return wrapper

def count_calls(
    function: Callable[P, R]
) -> Callable[P, R]:
    """Подсчитывает количество вызовов декорированной функции."""

    function
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        """Увеличивает счётчик и вызывает исходную функцию."""

        wrapper.calls += 1
        return function(*args, **kwargs)

    wrapper.calls = 0
    return wrapper

def retry(
    times: int = 3,
    delay: float = 0
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Создаёт декоратор повторного выполнения функции при ошибке."""

    if isinstance(times, bool) or not isinstance(times, int):
        raise TypeError("Количество попыток должно быть целым числом.")

    if times < 1:
        raise ValueError("Количество попыток должно быть не меньше 1.")

    if isinstance(delay, bool) or not isinstance(delay, (int, float)):
        raise TypeError("Задержка должна быть числом.")

    if delay < 0:
        raise ValueError("Задержка не может быть отрицательной.")

    def decorator(
        function: Callable[P, R]
    ) -> Callable[P, R]:
        """Оборачивает функцию механизмом повторных попыток."""

        function
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            """Повторяет вызов функции при возникновении исключения."""

            for attempt in range(times):
                try:
                    return function(*args, **kwargs)
                except Exception:
                    if attempt == times - 1:
                        raise

                    time.sleep(delay)

            raise RuntimeError("Не удалось выполнить функцию.")

        return wrapper

    return decorator
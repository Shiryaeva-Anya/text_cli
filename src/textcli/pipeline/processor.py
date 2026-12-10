"""Класс последовательного конвейера обработки текста."""

import logging
from collections.abc import Callable, Iterator

logger = logging.getLogger("textcli")

class TextProcessor:
    """Последовательно применяет функции преобразования к тексту."""

    def __init__(
        self,
        transformers: list[Callable[[str], str]] | None = None
    ) -> None:
        """Создаёт конвейер из списка функций."""

        if transformers is not None and not isinstance(transformers, list):
            raise TypeError("Преобразователи должны быть переданы списком.")

        self.transformers = list(transformers or [])

        if not all(callable(item) for item in self.transformers):
            raise TypeError("Все преобразователи должны быть функциями.")

    def add(self, transformer: Callable[[str], str]) -> None:
        """Добавляет функцию преобразования в конвейер."""

        if not callable(transformer):
            raise TypeError("Преобразователь должен быть функцией.")

        self.transformers.append(transformer)

    def process(self, text: str, verbose: bool = False) -> str:
        """Последовательно обрабатывает текст всеми функциями."""

        if not isinstance(text, str):
            raise TypeError("Входные данные должны быть строкой.")

        for index, transformer in enumerate(self.transformers, start=1):
            result = transformer(text)

            if not isinstance(result, str):
                raise TypeError(
                    "Результат преобразования должен быть строкой."
                )

            text = result

            function_name = getattr(
                transformer,
                "__name__",
                transformer.__class__.__name__,
            )

            logger.info(
                "Применён этап %s: %s; размер результата: %s символов",
                index,
                function_name,
                len(text),
            )

            if verbose:
                print(
                    f"Этап {index}: {function_name}; "
                    f"размер: {len(text)} символов"
                )

        return text

    def __len__(self) -> int:
        """Возвращает количество функций в конвейере."""

        return len(self.transformers)

    def __iter__(self) -> Iterator[Callable[[str], str]]:
        """Позволяет перебирать функции конвейера."""

        return iter(self.transformers)
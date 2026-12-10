"""Класс для анализа и хранения текстовых данных."""

import re
from collections.abc import Callable

class TextAnalyzer:
    """Хранит текст, применяет преобразования и собирает статистику."""

    def __init__(self, data: str = "") -> None:
        """Создаёт анализатор с исходным текстом."""

        if not isinstance(data, str):
            raise TypeError("Данные должны быть строкой.")

        self._data = data
        self._history: list[str] = []

    @property
    def data(self) -> str:
        """Возвращает текущий текст."""

        return self._data

    @data.setter
    def data(self, value: str) -> None:
        """Устанавливает новый текст."""

        if not isinstance(value, str):
            raise TypeError("Данные должны быть строкой.")

        self._data = value

    def __call__(self, transformer: Callable[[str], str]) -> str:
        """Применяет функцию преобразования к текущему тексту."""

        if not callable(transformer):
            raise TypeError("Преобразователь должен быть функцией.")

        result = transformer(self._data)

        if not isinstance(result, str):
            raise TypeError("Результат преобразования должен быть строкой.")

        self._history.append(self._data)
        self._data = result

        return self._data

    def __len__(self) -> int:
        """Возвращает количество символов в тексте."""

        return len(self._data)

    def __str__(self) -> str:
        """Возвращает краткое текстовое представление анализатора."""

        preview = self._data[:50]

        if len(self._data) > 50:
            preview += "..."

        return f"TextAnalyzer('{preview}')"

    def history(self) -> list[str]:
        """Возвращает копию истории предыдущих состояний текста."""

        return self._history.copy()

    def statistics(self) -> dict[str, int]:
        """Возвращает статистику текста."""

        words = re.findall(
            r"\b\w+\b",
            self._data,
            flags=re.UNICODE,
        )

        return {
            "characters": len(self._data),
            "words": len(words),
            "lines": len(self._data.splitlines()),
            "unique_words": len({
                word.lower() for word in words
            }),
        }
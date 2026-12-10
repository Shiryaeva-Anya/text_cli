"""Фабрики функций для преобразования текстовых данных."""

from collections.abc import Callable

def create_replacer(old: str, new: str) -> Callable[[str], str]:
    """Создаёт функцию замены одной подстроки другой."""

    if not isinstance(old, str) or not isinstance(new, str):
        raise TypeError("Искомая строка и замена должны быть строками.")

    def replace(text: str) -> str:
        """Заменяет все вхождения old на new."""

        if not isinstance(text, str):
            raise TypeError("Входные данные должны быть строкой.")

        return text.replace(old, new)

    return replace

def create_prefix_adder(prefix: str) -> Callable[[str], str]:
    """Создаёт функцию добавления префикса к непустым строкам."""

    if not isinstance(prefix, str):
        raise TypeError("Префикс должен быть строкой.")

    def add_prefix(text: str) -> str:
        """Добавляет указанный префикс к каждой непустой строке."""

        if not isinstance(text, str):
            raise TypeError("Входные данные должны быть строкой.")

        lines = text.splitlines(keepends=True)
        result = []

        for line in lines:
            content = line.rstrip("\r\n")
            ending = line[len(content):]

            if content.strip():
                result.append(prefix + content + ending)
            else:
                result.append(line)

        return "".join(result)

    return add_prefix

def create_word_filter(min_length: int) -> Callable[[str], str]:
    """Создаёт функцию фильтрации слов по минимальной длине."""

    if isinstance(min_length, bool) or not isinstance(min_length, int):
        raise TypeError("Минимальная длина должна быть целым числом.")

    if min_length < 0:
        raise ValueError("Минимальная длина не может быть отрицательной.")

    def filter_words(text: str) -> str:
        """Удаляет слова, длина которых меньше заданной."""

        if not isinstance(text, str):
            raise TypeError("Входные данные должны быть строкой.")

        result = []

        for line in text.splitlines(keepends=True):
            if line.endswith("\r\n"):
                ending = "\r\n"
                content = line[:-2]
            elif line.endswith(("\n", "\r")):
                ending = line[-1]
                content = line[:-1]
            else:
                ending = ""
                content = line

            words = content.split()
            filtered_words = [
                word for word in words
                if len(word) >= min_length
            ]

            result.append(" ".join(filtered_words) + ending)

        return "".join(result)

    return filter_words

def create_pipeline(
    functions: list[Callable[[str], str]]
) -> Callable[[str], str]:
    """Создаёт функцию последовательного применения преобразований."""

    if not isinstance(functions, list):
        raise TypeError("Конвейер должен быть списком функций.")

    if not all(callable(function) for function in functions):
        raise TypeError("Все элементы конвейера должны быть функциями.")

    def pipeline(text: str) -> str:
        """Последовательно применяет все функции к тексту."""

        if not isinstance(text, str):
            raise TypeError("Входные данные должны быть строкой.")

        for function in functions:
            text = function(text)

        return text

    return pipeline
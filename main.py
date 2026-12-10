"""Главный модуль консольного приложения Text CLI."""

import argparse
import logging
import sys
from collections.abc import Sequence
from pathlib import Path

from textcli import TextAnalyzer, __version__
from textcli.decorators.tools import log_calls
from textcli.factories import (
    create_prefix_adder,
    create_replacer,
    create_word_filter,
)
from textcli.pipeline import TextProcessor

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_OUTPUT = BASE_DIR / "data" / "output.txt"
LOG_PATH = BASE_DIR / "data" / "app.log"

logger = logging.getLogger("textcli")

class InputReadError(Exception):
    """Ошибка чтения входного файла."""

class InputFormatError(Exception):
    """Ошибка кодировки или формата входного файла."""

class OutputWriteError(Exception):
    """Ошибка записи выходного файла."""

def configure_logging() -> None:
    """Настраивает запись сообщений приложения в файл журнала."""

    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)

    for handler in logger.handlers[:]:
        logger.removeHandler(handler)
        handler.close()

    logger.setLevel(logging.INFO)

    file_handler = logging.FileHandler(
        LOG_PATH,
        mode="a",
        encoding="utf-8",
    )

    formatter = logging.Formatter(
        "[%(asctime)s] [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

def load_data(path: Path) -> str:
    """Читает текстовый файл в кодировке UTF-8."""

    path = Path(path)

    if not path.exists():
        raise InputReadError(f"Файл не найден: {path}")

    if not path.is_file():
        raise InputReadError(
            f"Указанный путь не является файлом: {path}"
        )

    try:
        return path.read_text(encoding="utf-8")

    except UnicodeDecodeError as error:
        raise InputFormatError(
            f"Неверная кодировка входного файла: {path}"
        ) from error

    except (PermissionError, OSError) as error:
        raise InputReadError(
            f"Не удалось прочитать файл: {error}"
        ) from error

def save_data(path: Path, data: str) -> None:
    """Записывает результат обработки в TXT-файл UTF-8."""

    path = Path(path)

    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(data, encoding="utf-8")

    except (PermissionError, OSError) as error:
        raise OutputWriteError(
            f"Не удалось записать выходной файл: {error}"
        ) from error

@log_calls
def print_analysis(data: str) -> None:
    """Выводит подробный анализ текстовых данных."""

    analyzer = TextAnalyzer(data)
    stats = analyzer.statistics()

    print("Анализ текста:")
    print(f"Количество символов: {stats['characters']}")
    print(f"Количество слов: {stats['words']}")
    print(f"Количество строк: {stats['lines']}")
    print(f"Количество уникальных слов: {stats['unique_words']}")

@log_calls
def print_stats(data: str) -> None:
    """Выводит краткую статистику текстовых данных."""

    analyzer = TextAnalyzer(data)
    stats = analyzer.statistics()

    print("Статистика:")
    print(f"Символы: {stats['characters']}")
    print(f"Слова: {stats['words']}")
    print(f"Строки: {stats['lines']}")

def build_parser() -> argparse.ArgumentParser:
    """Создаёт парсер аргументов командной строки."""

    parser = argparse.ArgumentParser(
        description=(
            "Text CLI — консольное приложение "
            "для обработки текстовых данных."
        ),
        epilog=(
            "Пример: python main.py -i data/input.txt "
            "--replace старый новый --prefix '»> ' --verbose"
        ),
    )

    parser.add_argument(
        "-i",
        "--input",
        type=Path,
        required=True,
        help="Обязательный путь к входному TXT-файлу.",
    )

    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help=(
            "Путь для сохранения результата "
            f"(по умолчанию: {DEFAULT_OUTPUT})."
        ),
    )

    parser.add_argument(
        "-m",
        "--mode",
        choices=["process", "analyze", "stats"],
        default="process",
        help=(
            "Режим работы: process — обработка, "
            "analyze — анализ, stats — статистика."
        ),
    )

    parser.add_argument(
        "--replace",
        nargs=2,
        metavar=("OLD", "NEW"),
        help="Заменяет указанную подстроку OLD на NEW.",
    )

    parser.add_argument(
        "--prefix",
        type=str,
        help="Добавляет указанный префикс к непустым строкам.",
    )

    parser.add_argument(
        "--min-length",
        type=int,
        help="Удаляет слова, длина которых меньше указанного значения.",
    )

    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help="Включает подробный вывод этапов обработки.",
    )

    return parser

def main(argv: Sequence[str] | None = None) -> int:
    """Запускает приложение и возвращает код завершения."""

    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        configure_logging()

    except (PermissionError, OSError) as error:
        print(
            f"Не удалось создать журнал приложения: {error}",
            file=sys.stderr,
        )
        return 2

    logger.info("Запуск Text CLI версии %s", __version__)
    logger.info("Аргументы командной строки успешно обработаны")
    logger.info("Режим работы: %s", args.mode)
    logger.info("Входной файл: %s", args.input)
    logger.info("Выходной файл: %s", args.output)

    if args.min_length is not None and args.min_length < 0:
        print(
            "Ошибка: минимальная длина слова не может быть отрицательной.",
            file=sys.stderr,
        )
        logger.error("Указана отрицательная минимальная длина")
        return 1

    try:
        data = load_data(args.input)

    except InputReadError as error:
        print(f"Ошибка чтения: {error}", file=sys.stderr)
        logger.error("%s", error)
        return 1

    except InputFormatError as error:
        print(f"Ошибка формата: {error}", file=sys.stderr)
        logger.error("%s", error)
        return 3

    logger.info(
        "Файл успешно загружен: %s (%s символов)",
        args.input,
        len(data),
    )

    if not data:
        print("Предупреждение: входной файл пуст.")
        logger.warning("Входной файл пуст")

    if args.mode == "analyze":
        print_analysis(data)
        logger.info("Анализ текста завершён")
        logger.info("Работа приложения завершена")
        return 0

    if args.mode == "stats":
        print_stats(data)
        logger.info("Получение статистики завершено")
        logger.info("Работа приложения завершена")
        return 0

    transformers = []

    try:
        if args.replace:
            old, new = args.replace
            transformers.append(create_replacer(old, new))
            logger.info("Добавлен этап замены текста")

        if args.prefix is not None:
            transformers.append(create_prefix_adder(args.prefix))
            logger.info("Добавлен этап добавления префикса")

        if args.min_length is not None:
            transformers.append(create_word_filter(args.min_length))
            logger.info("Добавлен этап фильтрации слов")

        if not transformers:
            logger.warning(
                "Фильтры не заданы: текст не будет изменён"
            )

        processor = TextProcessor(transformers)

        logger.info(
            "Количество этапов обработки: %s",
            len(processor),
        )
        logger.info("Начало обработки текста")

        result = processor.process(
            data,
            verbose=args.verbose,
        )

        logger.info("Обработка текста успешно завершена")

    except (TypeError, ValueError) as error:
        print(f"Ошибка обработки: {error}", file=sys.stderr)
        logger.error("Ошибка обработки: %s", error)
        return 1

    try:
        save_data(args.output, result)

    except OutputWriteError as error:
        print(f"Ошибка записи: {error}", file=sys.stderr)
        logger.error("%s", error)
        return 2

    print(f"Результат сохранён в файл: {args.output}")

    logger.info("Результат сохранён: %s", args.output)
    logger.info("Работа приложения завершена успешно")

    return 0

if __name__ == "__main__":
    sys.exit(main())
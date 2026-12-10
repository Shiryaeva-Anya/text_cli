#!/bin/bash

# Переход в корневую папку проекта
cd "$(dirname "$0")/.." || exit 1

# Настройка пути к исходному коду
export PYTHONPATH="src${PYTHONPATH:+:$PYTHONPATH}"

echo "=================================="
echo "ДЕМОНСТРАЦИЯ TEXT CLI"
echo "=================================="

echo ""
echo "1. Справка программы"
python main.py --help || exit 1

echo ""
echo "2. Обычная обработка текста"
python main.py -i data/input.txt -o data/output.txt || exit 1

echo ""
echo "3. Замена слова"
python main.py -i data/input.txt -o data/output.txt --replace "старый" "новый" || exit 1

echo ""
echo "4. Добавление префикса"
python main.py -i data/input.txt -o data/output.txt --prefix "»> " || exit 1

echo ""
echo "5. Фильтрация коротких слов"
python main.py -i data/input.txt -o data/output.txt --min-length 5 || exit 1

echo ""
echo "6. Анализ текста"
python main.py -i data/input.txt --mode analyze || exit 1

echo ""
echo "7. Статистика текста"
python main.py -i data/input.txt --mode stats || exit 1

echo ""
echo "8. Комплексная обработка текста"
python main.py -i data/input.txt -o data/output.txt \
    --replace "старый" "новый" \
    --prefix "»> " \
    --min-length 5 \
    --verbose || exit 1

echo ""
echo "=================================="
echo "ИТОГОВЫЙ ИЗМЕНЕННЫЙ ТЕКСТ:"
echo "=================================="

if [ -f data/output.txt ]; then
    cat data/output.txt
else
    echo "Выходной файл не найден."
    exit 1
fi

echo ""
echo "=================================="
echo "ДЕМОНСТРАЦИЯ ЗАВЕРШЕНА"
echo "=================================="
# MacroeconomicData Analyzer

## Описание

Скрипт читает CSV-файлы с макроэкономическими показателями по странам и строит отчеты (cредний ВВП по странам).

Отчет:
- собирается по всем переданным файлам одновременно;
- считает среднее арифметическое по колонке `gdp` для каждой страны;
- сортируется по убыванию среднего ВВП;
- выводится в консоль в виде таблицы через `tabulate`.

## Требования

- Python 3.10+

## Установка

1) Создайте виртуальное окружение (опционально, но рекомендовано)

```bash
python -m venv .venv
```

2) Активируйте окружение

```bash
.venv\Scripts\activate.bat
```

3) Установите зависимости

```bash
pip install -r requirements.txt
```

## Использование

```bash
python main.py --files economic1.csv economic2.csv --report average-gdp
```

Параметры:
- `--files` — список путей к CSV-файлам (обязательный)
- `--report` — имя отчета (обязательный). Сейчас доступно: `average-gdp`

## Формат входного файла

```text
country,year,gdp,gdp_growth,inflation,unemployment,population,continent
United States,2023,25462,2.1,3.4,3.7,339,North America
United States,2022,23315,2.1,8.0,3.6,338,North America
China,2023,17963,5.2,2.5,5.2,1425,Asia
```

## Тесты

Покрытие тестами = 76%
```bash
pytest
```

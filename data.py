from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence


@dataclass(frozen=True)
class CountryRow:
    """
    Представляет строку данных о стране и ее ВВП.
    """
    country: str
    gdp: float


def load_rows(file_paths: Sequence[str]) -> list[CountryRow]:
    """
    Загружает данные о странах из указанных CSV файлов.

    :param file_paths: Список путей к CSV файлам.
    :type file_paths: Sequence[str]
    :return: Список объектов CountryRow, содержащих данные о странах и их ВВП.
    :rtype: list[CountryRow]
    """
    rows: list[CountryRow] = []
    for file_path in file_paths:
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        with path.open("r", newline="", encoding="utf-8") as handle:
            reader = csv.DictReader(handle)
            if reader.fieldnames is None:
                raise ValueError(f"Empty or invalid CSV header in {file_path}")
            for raw in reader:
                country = (raw.get("country") or "").strip()
                gdp_raw = (raw.get("gdp") or "").strip()
                if not country or not gdp_raw:
                    raise ValueError(
                        f"Missing required data at line {reader.line_num} in {file_path}"
                    )
                try:
                    gdp = float(gdp_raw)
                except ValueError:
                    raise ValueError(
                        f"Invalid gdp value '{gdp_raw}' at line {reader.line_num} in {file_path}"
                    ) from None
                rows.append(CountryRow(country=country, gdp=gdp))
    return rows

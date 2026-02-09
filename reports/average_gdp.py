from __future__ import annotations

from collections.abc import Iterable

from data import CountryRow


def report_average_gdp(rows: Iterable[CountryRow]) -> list[list[object]]:
    """
    Генерирует отчет о среднем ВВП по странам.

    :param rows: Итерация по объектам CountryRow, содержащим данные о странах и их ВВП.
    :type rows: Iterable[CountryRow]
    :return: Список строк отчета, каждая строка содержит название страны и средний ВВП.
    :rtype: list[list[object]]
    """
    totals: dict[str, list[float]] = {}
    for row in rows:
        totals.setdefault(row.country, []).append(row.gdp)

    report_rows: list[list[object]] = []
    for country, values in totals.items():
        avg_gdp = sum(values) / len(values)
        report_rows.append([country, avg_gdp])

    report_rows.sort(key=lambda item: item[1], reverse=True)
    return report_rows

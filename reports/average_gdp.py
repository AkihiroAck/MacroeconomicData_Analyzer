from __future__ import annotations

from collections.abc import Iterable

from data import CountryRow
from reports.types import ReportResult


def report_average_gdp(rows: Iterable[CountryRow]) -> ReportResult:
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
        gdp = sum(values) / len(values)
        report_rows.append([country, gdp])

    report_rows.sort(key=lambda item: item[1], reverse=True)
    return ReportResult(headers=["country", "gdp"], rows=report_rows)

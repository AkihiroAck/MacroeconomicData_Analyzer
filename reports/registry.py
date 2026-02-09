"""Реестр отчетов"""

from __future__ import annotations

from typing import Callable, Iterable

from data import CountryRow
from reports.average_gdp import report_average_gdp

ReportFn = Callable[[Iterable[CountryRow]], list[list[object]]]

REPORTS: dict[str, ReportFn] = {
    "average-gdp": report_average_gdp,
}

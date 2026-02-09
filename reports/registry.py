"""Реестр отчетов"""

from __future__ import annotations

from typing import Callable, Iterable

from data import CountryRow
from reports.average_gdp import report_average_gdp
from reports.types import ReportResult


ReportFn = Callable[[Iterable[CountryRow]], ReportResult]

REPORTS: dict[str, ReportFn] = {
    "average-gdp": report_average_gdp,
}

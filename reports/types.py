from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence


@dataclass(frozen=True)
class ReportResult:
    """Результат отчета с заголовками и строками."""

    headers: Sequence[str]
    rows: list[list[object]]
    index_header: str = "#"

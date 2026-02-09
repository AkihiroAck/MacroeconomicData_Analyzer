from __future__ import annotations

import argparse
import sys
from typing import Sequence

from tabulate import tabulate
from data import load_rows
from reports.registry import REPORTS


def build_parser() -> argparse.ArgumentParser:
	"""Создает и настраивает парсер аргументов командной строки."""
	parser = argparse.ArgumentParser(description="Generate macroeconomic reports.")
	parser.add_argument(
		"--files",
		nargs="+",
		required=True,
		help="Input CSV file paths.",
	)
	parser.add_argument(
		"--report",
		required=True,
		choices=sorted(REPORTS.keys()),
		help="Report name to generate.",
	)
	return parser


def run_report(file_paths: Sequence[str], report_name: str) -> str:
	"""
	Генерирует отчет на основе указанных CSV файлов и выбранного типа отчета.

    :param file_paths: Список путей к CSV файлам, содержащим данные о странах и их ВВП.
    :type file_paths: Sequence[str]
    :param report_name: Название отчета для генерации. Должно соответствовать одному из ключей в реестре REPORTS.
    :type report_name: str
    :return: Сформатированный отчет в виде строки.
    :rtype: str
	"""
	rows = load_rows(file_paths)
	report_fn = REPORTS[report_name]
	report_result = report_fn(rows)

	headers = [report_result.index_header, *report_result.headers]
	return tabulate(
		report_result.rows,
		headers=headers,
		tablefmt="simple_outline",
		floatfmt=".2f",
		showindex=1,
	)


def main(argv: Sequence[str] | None = None) -> int:
	"""Основная функция, которая обрабатывает аргументы командной строки, генерирует отчет и выводит его."""
	parser = build_parser()
	args = parser.parse_args(argv)
	try:
		output = run_report(args.files, args.report)
	except (FileNotFoundError, ValueError) as exc:
		print(f"ERROR: {exc}", file=sys.stderr)
		return 2
	print(output)
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

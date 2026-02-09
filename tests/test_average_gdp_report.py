from __future__ import annotations

from pathlib import Path
import sys

import pytest

ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT_DIR))

from main import run_report


@pytest.fixture()
def sample_files(tmp_path: Path) -> list[str]:
    """
    Создает временные CSV файлы с тестовыми данными для отчета о среднем ВВП.
    
    :param tmp_path: Временный путь для создания файлов.
    :type tmp_path: Path
    :return: Список путей к созданным CSV файлам.
    :rtype: list[str]
    """
    content_a = (
        "country,year,gdp,gdp_growth,inflation,unemployment,population,continent\n"
        "United States,2023,25462,2.1,3.4,3.7,339,North America\n"
        "United States,2022,23315,2.1,8.0,3.6,338,North America\n"
        "Germany,2023,4086,-0.3,6.2,3.0,83,Europe\n"
    )
    content_b = (
        "country,year,gdp,gdp_growth,inflation,unemployment,population,continent\n"
        "United States,2021,22994,5.9,4.7,5.3,337,North America\n"
        "China,2023,17963,5.2,2.5,5.2,1425,Asia\n"
        "China,2022,17734,3.0,2.0,5.6,1423,Asia\n"
    )

    file_a = tmp_path / "a.csv"
    file_b = tmp_path / "b.csv"
    file_a.write_text(content_a, encoding="utf-8")
    file_b.write_text(content_b, encoding="utf-8")
    return [str(file_a), str(file_b)]


def test_average_gdp_report_sorted(sample_files: list[str]) -> None:
    """
    Тестирует сортировку отчета о среднем ВВП по убыванию.
    
    :param sample_files: Список путей к тестовым CSV файлам.
    :type sample_files: list[str]
    """
    output = run_report(sample_files, "average-gdp")

    assert "avg_gdp" in output

    # Expect sorted by avg_gdp desc: United States, China, Germany
    us_pos = output.find("United States")
    china_pos = output.find("China")
    germany_pos = output.find("Germany")
    assert us_pos != -1
    assert china_pos != -1
    assert germany_pos != -1
    assert us_pos < china_pos < germany_pos

    assert "23923.67" in output
    assert "17848.50" in output
    assert "4086.00" in output


def test_average_gdp_report_handles_missing_file(tmp_path: Path) -> None:
    """
    Тестирует обработку отсутствующего файла при генерации отчета о среднем ВВП.
    
    :param tmp_path: Временный путь для создания файлов.
    :type tmp_path: Path
    """
    missing = tmp_path / "missing.csv"
    with pytest.raises(FileNotFoundError):
        run_report([str(missing)], "average-gdp")


def test_run_report_invalid_report_key(sample_files: list[str]) -> None:
    """
    Тестирует обработку недопустимого ключа отчета при генерации отчета о среднем ВВП.
    
    :param sample_files: Список путей к тестовым CSV файлам.
    :type sample_files: list[str]
    """
    with pytest.raises(KeyError):
        run_report(sample_files, "unknown-report")


def test_run_report_invalid_gdp_value(tmp_path: Path) -> None:
    content = (
        "country,year,gdp,gdp_growth,inflation,unemployment,population,continent\n"
        "United States,2023,not-a-number,2.1,3.4,3.7,339,North America\n"
    )
    file_path = tmp_path / "bad.csv"
    file_path.write_text(content, encoding="utf-8")

    with pytest.raises(ValueError, match="Invalid gdp value"):
        run_report([str(file_path)], "average-gdp")

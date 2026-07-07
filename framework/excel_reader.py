from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

from openpyxl import load_workbook


@dataclass(frozen=True)
class TestCaseRow:
    test_id: str
    description: str
    run: bool
    markers: str
    data: dict[str, Any]


class ExcelSuiteReader:
    """Reads execution control and data from an Excel workbook."""

    REQUIRED_HEADERS = {"test_id", "description", "run", "markers"}

    def __init__(self, workbook_path: Path, sheet_name: str) -> None:
        self.workbook_path = workbook_path
        self.sheet_name = sheet_name

    def rows_to_run(self) -> list[TestCaseRow]:
        if not self.workbook_path.exists():
            raise FileNotFoundError(f"Excel suite not found: {self.workbook_path}")

        workbook = load_workbook(self.workbook_path, data_only=True)
        if self.sheet_name not in workbook.sheetnames:
            raise ValueError(f"Sheet '{self.sheet_name}' not found in {self.workbook_path}")

        sheet = workbook[self.sheet_name]
        headers = [str(cell.value).strip() for cell in sheet[1] if cell.value]
        missing = self.REQUIRED_HEADERS.difference(headers)
        if missing:
            raise ValueError(f"Missing Excel headers: {', '.join(sorted(missing))}")

        cases: list[TestCaseRow] = []
        for values in sheet.iter_rows(min_row=2, values_only=True):
            raw = dict(zip(headers, values))
            if not any(value is not None for value in raw.values()):
                continue

            run_flag = str(raw.get("run", "")).strip().lower() in {"yes", "y", "true", "1"}
            data = {
                key: value
                for key, value in raw.items()
                if key not in self.REQUIRED_HEADERS and value is not None
            }
            cases.append(
                TestCaseRow(
                    test_id=str(raw["test_id"]).strip(),
                    description=str(raw.get("description", "")).strip(),
                    run=run_flag,
                    markers=str(raw.get("markers", "") or "").strip(),
                    data=data,
                )
            )

        return [case for case in cases if case.run]


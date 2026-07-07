from __future__ import annotations

from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.worksheet.table import Table, TableStyleInfo


ROOT_DIR = Path(__file__).resolve().parents[1]
OUTPUT = ROOT_DIR / "test_data" / "test_suite.xlsx"


def main() -> None:
    OUTPUT.parent.mkdir(exist_ok=True)

    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Smoke"

    headers = [
        "test_id",
        "description",
        "run",
        "markers",
        "username",
        "password",
        "expected_title",
        "expected_error",
    ]
    rows = [
        [
            "TC_UI_001",
            "Valid user can login and see inventory page",
            "Yes",
            "ui,smoke",
            "standard_user",
            "secret_sauce",
            "Products",
            "",
        ],
        [
            "TC_UI_002",
            "Locked out user sees correct error",
            "Yes",
            "ui,regression",
            "locked_out_user",
            "secret_sauce",
            "",
            "Sorry, this user has been locked out.",
        ],
    ]

    sheet.append(headers)
    for row in rows:
        sheet.append(row)

    for cell in sheet[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="1F4E78")

    for column_cells in sheet.columns:
        max_length = max(len(str(cell.value or "")) for cell in column_cells)
        sheet.column_dimensions[column_cells[0].column_letter].width = max_length + 2

    table_ref = f"A1:H{len(rows) + 1}"
    table = Table(displayName="SmokeSuite", ref=table_ref)
    style = TableStyleInfo(
        name="TableStyleMedium2",
        showFirstColumn=False,
        showLastColumn=False,
        showRowStripes=True,
        showColumnStripes=False,
    )
    table.tableStyleInfo = style
    sheet.add_table(table)

    workbook.save(OUTPUT)
    print(f"Created {OUTPUT}")


if __name__ == "__main__":
    main()


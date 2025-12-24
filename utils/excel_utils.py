from openpyxl import load_workbook
from datetime import datetime


def read_excel(file_path):
    wb = load_workbook(file_path)
    sheet = wb.active
    data = []

    for row in range(2, sheet.max_row + 1):
        data.append((
            row,
            sheet.cell(row, 2).value,
            sheet.cell(row, 3).value
        ))
    return data


def write_result(file_path, row, result):
    wb = load_workbook(file_path)
    sheet = wb.active

    sheet.cell(row, 4).value = datetime.now().date()
    sheet.cell(row, 5).value = datetime.now().time().strftime("%H:%M:%S")
    sheet.cell(row, 7).value = result

    wb.save(file_path)

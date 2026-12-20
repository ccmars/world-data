import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Alignment, Border, Font, Side
from openpyxl.utils import get_column_letter

from common.config import DATASETS, REPOSITORY_URL
from common.data import read_dataset

DOCUMENT_CREATOR = REPOSITORY_URL.removeprefix('https://')
HEADER_ROW = 1

# Matches the header style pandas 2 applied by default; pandas 3 no longer styles headers
HEADER_FONT = Font(bold=True)
HEADER_BORDER = Border(left=Side(style='thin'), right=Side(style='thin'), top=Side(style='thin'), bottom=Side(style='thin'))
HEADER_ALIGNMENT = Alignment(horizontal='center', vertical='top')


def style_header_row(worksheet):
    for cell in worksheet[HEADER_ROW]:
        cell.font = HEADER_FONT
        cell.border = HEADER_BORDER
        cell.alignment = HEADER_ALIGNMENT


def size_text_columns(worksheet, data_frame):
    """Widen each text column to fit its longest value or header."""
    for column_number, column_name in enumerate(data_frame.columns, start=1):
        column = data_frame[column_name]
        if pd.api.types.is_numeric_dtype(column):
            continue
        longest_value = column.dropna().astype(str).map(len).max()
        worksheet.column_dimensions[get_column_letter(column_number)].width = max(longest_value, len(column_name))


def write_workbook(dataset):
    output_path = dataset.output_path('xlsx', 'xlsx')
    data_frame = read_dataset(dataset)
    data_frame.to_excel(output_path, index=False, sheet_name=dataset.title) # NaNs are written as empty cells

    workbook = load_workbook(output_path)
    workbook.properties.creator = DOCUMENT_CREATOR
    worksheet = workbook[dataset.title]
    style_header_row(worksheet)
    size_text_columns(worksheet, data_frame)
    workbook.save(output_path)


def main():
    for dataset in DATASETS:
        write_workbook(dataset)


if __name__ == '__main__':
    main()

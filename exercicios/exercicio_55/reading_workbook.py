# Exercício 55 - Usando a biblioteca openpyxl - Baseado na aula do curso do professor
# Otávio Miranda.
from pathlib import Path
from openpyxl import Workbook, load_workbook
from openpyxl.cell import Cell
from openpyxl.worksheet.worksheet import Worksheet


ROOT_FOLDER = Path(__file__).parent
WORKBOOK_PATH = ROOT_FOLDER / 'workbook.xlsx'

workbook: Workbook = load_workbook(WORKBOOK_PATH)  # type: ignore

sheet_name = 'Sheet'

worksheet: Worksheet = workbook[sheet_name]

row: tuple[Cell]
# Iterando valores da tabela e alterando a idade do João.
for row in worksheet.iter_rows(min_row=2):  # type: ignore
    for cell in row:
        print(cell.value, end='\t')

        if cell.value == 'João':
            worksheet.cell(cell.row, 2, 23)

    print()

workbook.save(WORKBOOK_PATH)

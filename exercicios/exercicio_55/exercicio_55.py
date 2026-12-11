# Exercício 55 - Usando o deque da biblioteca openpyxl - Baseado na aula do curso do professor
# Otávio Miranda.
from pathlib import Path
from openpyxl import Workbook
from openpyxl.worksheet.worksheet import Worksheet


ROOT_FOLDER = Path(__file__).parent
WORKBOOK_PATH = ROOT_FOLDER / 'workbook.xlsx'

workbook = Workbook()
worksheet: Worksheet = workbook.active  # type: ignore

worksheet.cell(1, 1, 'Nome')
worksheet.cell(1, 2, 'Idade')
worksheet.cell(1, 3, 'Nota')

students = [
    ['João', 22, 10],
    ['Maria', 25, 8.5],
    ['Lucas', 30, 7],
    ['Ana', 24, 9],
    ['Mateus', 20, 5.5],
]

# Forma mais complexa.
# for i, student_row in enumerate(students, start=2):
#    for j, student_column in enumerate(student_row, start=1):
#        worksheet.cell(i, j, student_column)

for student in students:
    worksheet.append(student)

workbook.save(WORKBOOK_PATH)

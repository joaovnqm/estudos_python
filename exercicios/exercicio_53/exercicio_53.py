# Exercício 53 - Usando a biblioteca pypdf2 - Baseado na aula do curso do professor Otávio Miranda.
from pathlib import Path
from PyPDF2 import PdfReader, PdfWriter


PASTA_RAIZ = Path(__file__).parent
PASTA_ORIGINAIS = PASTA_RAIZ / 'pdfs_originais'
PASTA_NOVA = PASTA_RAIZ / 'arquivos_novos'

RELATORIO_BACEN = PASTA_ORIGINAIS / 'boletim_focus.pdf'
PASTA_NOVA.mkdir(exist_ok=True)

reader = PdfReader(RELATORIO_BACEN)
print(len(reader.pages))

for page in reader.pages:
    print(page)
    print()

page_0 = reader.pages[0]

print(page_0.extract_text())

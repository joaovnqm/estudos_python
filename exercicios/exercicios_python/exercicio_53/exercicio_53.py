# Exercício 53 - Usando a biblioteca pypdf2 - Baseado na aula do curso do professor Otávio Miranda.
from pathlib import Path
from PyPDF2 import PdfReader, PdfWriter, PdfMerger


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


# Gerando um PDF com apenas a primeira página da fonte.
writer = PdfWriter()
writer.add_page(page_0)

with open(PASTA_NOVA / 'page_0_unica.pdf', 'wb') as arquivo:
    writer.write(arquivo)  # type: ignore

novo_writer = PdfWriter()

# Gerando um PDF com todas as páginas da fonte.
with open(PASTA_NOVA / 'Novo_PDF.pdf', 'wb') as arquivo:
    for page in reader.pages:
        novo_writer.add_page(page)

    novo_writer.write(arquivo)  # type: ignore

# Gerando um PDF de cada página.
for i, page in enumerate(reader.pages):
    writer_por_pagina = PdfWriter()
    with open(PASTA_NOVA / f'pagina{i}.pdf', 'wb') as arquivo:
        writer_por_pagina.add_page(page)
        writer_por_pagina.write(arquivo)  # type: ignore

# Realizando o merge de dois PDFs.
files = [
    PASTA_NOVA / 'pagina0.pdf',
    PASTA_NOVA / 'pagina1.pdf'
]

merger = PdfMerger()
for file in files:
    merger.append(file)  # type: ignore

with open(PASTA_NOVA / 'PDF_merged.pdf', 'wb') as arquivo:
    merger.write(arquivo)  # type: ignore

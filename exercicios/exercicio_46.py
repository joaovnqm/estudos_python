# Exercício 46 - Usando a biblioteca csv - Baseado na aula do curso do professor Otávio Miranda.
# Lendo um arquivo CSV (Comma Separated Values)
from pathlib import Path
import csv


CAMINHO_CSV = Path(__file__).parent / 'arquivos/arquivo.csv'
# Lendo linha a linha de forma mais bruta.
with open(CAMINHO_CSV, 'r') as arquivo:
    leitor = csv.reader(arquivo)

    for linha in leitor:
        print(linha)

# Lendo linha a linha de forma de dicionário.
with open(CAMINHO_CSV, 'r') as arquivo:
    leitor = csv.DictReader(arquivo)

    for linha in leitor:
        print(linha)

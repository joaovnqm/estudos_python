# Exercício 46 - Usando a biblioteca csv - Baseado na aula do curso do professor Otávio Miranda.
# Lendo um arquivo CSV (Comma Separated Values).
from pathlib import Path
import csv


CAMINHO_CSV_LEITURA = Path(__file__).parent / 'arquivos/arquivo_leitura.csv'
# Lendo linha a linha de forma mais bruta.
with open(CAMINHO_CSV_LEITURA, 'r') as arquivo:
    leitor = csv.reader(arquivo)

    for linha in leitor:
        print(linha)

# Lendo linha a linha de forma de dicionário.
with open(CAMINHO_CSV_LEITURA, 'r') as arquivo:
    leitor = csv.DictReader(arquivo)

    for linha in leitor:
        print(linha)

# Escrevendo em um arquivo CSV.
CAMINHO_CSV_ESCRITA = Path(__file__).parent / 'arquivos/arquivo_escrita.csv'

lista_clientes = [
    {'Nome': 'João Victor', 'Endereço': 'Rua 1'},
    {'Nome': 'Maria', 'Endereço': 'Rua 2'},
    {'Nome': 'Guilherme', 'Endereço': 'Rua 3'},
]

with open(CAMINHO_CSV_ESCRITA, 'w') as arquivo_escrita:
    nome_colunas = lista_clientes[0].keys()
    escritor = csv.writer(arquivo_escrita)
    escritor.writerow(nome_colunas)
    for cliente in lista_clientes:
        escritor.writerow(cliente.values())

# Agora com dicionários.
with open(CAMINHO_CSV_ESCRITA, 'w') as arquivo_escrita:
    nome_colunas = lista_clientes[0].keys()
    escritor = csv.DictWriter(arquivo_escrita, fieldnames=nome_colunas)
    escritor.writeheader()

    for cliente in lista_clientes:
        print(cliente)
        escritor.writerow(cliente)

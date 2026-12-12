# Exercício 44 - Usando o os.getsize ou o os.stat - Baseado na aula do curso do professor Otávio Miranda.
# Usando através de exemplos com a biblioteca math.
import math
import os
from itertools import count


def formata_tamanho(tamanho_em_bytes: int, base: int = 1024) -> str:
    """Formata um tamnho de bytes para a unidade apropriada."""
    if tamanho_em_bytes <= 0:
        return '0B'

    abreviacao_tamanhos = 'B', 'KB', 'MB', 'GB', 'TB', 'PB'
    indice_abreviacao_tamanhos = int(math.log(tamanho_em_bytes, base))
    potencia = base ** indice_abreviacao_tamanhos
    tamanho_final = round(tamanho_em_bytes / potencia, 2)
    abreviacao_tamanho = abreviacao_tamanhos[indice_abreviacao_tamanhos]
    return f'{tamanho_final} {abreviacao_tamanho}'


caminho = os.path.join('/Users', 'joaov', 'OneDrive', 'Área de Trabalho', 'Projetos', 'Estudos',
                       'estudos_python', 'exercicios')
counter = count()
for root, dirs, files in os.walk(caminho):
    the_counter = next(counter)
    print(the_counter, 'Pasta atual', root)

    for dir_ in dirs:
        print('  ', the_counter, 'Dir:', dir_)

    for file_ in files:
        caminho_completo_arquivo = os.path.join(root, file_)
        # tamanho = os.path.getsize(caminho_completo_arquivo)
        stats = os.stat(caminho_completo_arquivo)
        tamanho = stats.st_size
        print('  ', the_counter, 'FILE:', file_, formata_tamanho(tamanho))

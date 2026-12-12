# Exercício 43 - Usando o os.path - Baseado na aula do curso do professor Otávio Miranda.
import os


# Define o caminho do arquivo no computador, independentemente do sistema operacional.
caminho = os.path.join('estudos_python', 'exercicios', 'arquivo.txt')
print(caminho)
diretorio, arquivo = os.path.split(caminho)
print(arquivo)

# Verificando se um caminho existe.
print(os.path.exists('/Users/joaov/OneDrive/Área de Trabalho/Projetos/Estudos/estudos_python'
                     '/exercicios'))

# Retornando o caminho absoluto.
print(os.path.abspath('.'))

# Retornando o base name (nome da parte final do caminho) e o diretório.
print(os.path.basename(caminho))
print(os.path.basename(diretorio))
print(os.path.dirname(caminho))

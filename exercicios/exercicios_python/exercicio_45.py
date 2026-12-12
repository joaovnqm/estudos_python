# Exercício 45 - Usando a biblioteca json - Baseado na aula do curso do professor Otávio Miranda.
# Manipulando json, fazendo o load e o dump em strings.
import json
import os
from typing import TypedDict
from pprint import pprint


class Filme(TypedDict):
    title: str
    original_title: str
    is_movie: bool
    imdb_rating: float
    year: int
    characters: list[str]
    budget: None | float


string_json = '''
{
  "title": "O Senhor dos Anéis: A Sociedade do Anel",
  "original_title": "The Lord of the Rings: The Fellowship of the Ring",
  "is_movie": true,
  "imdb_rating": 8.8,
  "year": 2001,
  "characters": ["Frodo", "Sam", "Gandalf", "Legolas", "Boromir"],
  "budget": null
}
'''

filme: Filme = json.loads(string_json)
pprint(filme, width=40)
print(json.dumps(filme, ensure_ascii=False, indent=2))

# Agora, manipulando arquivos através do load e do dump.
NOME_ARQUIVO = 'exercicio_45.json'
CAMINHO_ABSOLUTO_ARQUIVO = os.path.join(
    os.path.dirname(__file__),
    'arquivos',
    NOME_ARQUIVO
)

with open(CAMINHO_ABSOLUTO_ARQUIVO, 'w') as arquivo:
    json.dump(filme, arquivo, ensure_ascii=False, indent=2)

with open(CAMINHO_ABSOLUTO_ARQUIVO, 'r') as arquivo:
    filme_o_senhor_dos_aneis = json.load(arquivo)
    print(filme_o_senhor_dos_aneis)

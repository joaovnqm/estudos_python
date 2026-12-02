# Exercício 45 - Usando a biblioteca json - Baseado na aula do curso do professor Otávio Miranda.
import json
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

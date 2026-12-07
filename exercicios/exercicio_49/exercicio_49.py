# Exercício 49 - Usando a http  - Baseado na aula do curso do professor Otávio Miranda.
import requests

url = 'http://localhost:8000/'
response = requests.get(url)

print(response.status_code)
print(response.headers)
print(response.content)

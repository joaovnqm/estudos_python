# Exercício 40 - Data Classes - Baseado na aula do curso do professor Otávio Miranda.
from dataclasses import dataclass


@dataclass
class Pessoa:
    nome: str
    sobrenome: str
    idade: int
    cpf: int
    interesses: list

    @property
    def nome_completo(self):
        return f'{self.nome} {self.sobrenome}'

    @nome_completo.setter
    def nome_completo(self, valor):
        nome, *sobrenome = valor.split()
        self.nome = nome
        self.sobrenome = ' '.join(sobrenome)


pessoa1 = Pessoa('João', 'Macêdo', 22, 12345678901, ['Programação', 'Café', 'Jogos Eletrônicos'])
print(pessoa1)
print(pessoa1.nome_completo)

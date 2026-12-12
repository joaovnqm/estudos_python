# Módulo cliente.py - Possui as classes "Pessoa" e "Cliente" (que herda de pessoa). Ambas guardam informações importantes do cliente do banco.
from exercicios.exercicios_python.exercicio_39.conta import ContaCorrente, ContaPoupanca


class Pessoa:
    """Classe Pessoa que serve como molde principal da classe cliente."""

    def __init__(self, nome: str, idade: int) -> None:
        self._nome = nome
        self._idade = idade

    @property
    def nome(self) -> str:
        return self._nome

    @nome.setter
    def nome(self, nome: str):
        self._nome = nome

    @property
    def idade(self) -> int:
        return self._idade

    @idade.setter
    def idade(self, idade: int):
        self._idade = idade


class Cliente(Pessoa):
    """Classe Cliente que faz a agregação da pessoa com uma conta, logo um cliente tem uma conta."""

    def __init__(self, nome: str, idade: int) -> None:
        super().__init__(nome, idade)
        self.conta: ContaCorrente | ContaPoupanca | None = None

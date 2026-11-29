# Módulo conta.py - Possui a classe "Conta" que é abstrata e as classes "ContaCorrente" e
# "ContaPoupanca" que herdam da classe "Conta".
from abc import ABC, abstractmethod


class Conta(ABC):
    """Classe Conta que serve como um molde para classes filhas, contém informações necessárias
    para as contas dos dois tipos utilizadas nesse sistema bancário."""

    def __init__(self, agencia: int, numero_conta: int, saldo: float) -> None:
        self._agencia = agencia
        self._numero_conta = numero_conta
        self._saldo = saldo

    @property
    def agencia(self):
        return self._agencia

    @property
    def numero_conta(self):
        return self._numero_conta

    @property
    def saldo(self):
        return self._saldo

    @abstractmethod
    def sacar(self, valor: float):
        pass

    @abstractmethod
    def depositar(self, valor: float):
        self._saldo += valor
        return "Depósito realizado com sucesso!"


class ContaCorrente(Conta):
    """Classe do tipo conta corrente. A classe herda da classe Conta."""

    def __init__(self, agencia: int, numero_conta: int, saldo: float = 0, limite_adicional: float = 0, limite_usado: float = 0) -> None:
        super().__init__(agencia, numero_conta, saldo)
        self._limite_adicional = limite_adicional
        self._limite_usado = limite_usado

    def sacar(self, valor: float):
        if valor <= 0:
            return "Insira um valor válido."

        elif valor <= self._saldo:
            self._saldo -= valor
            return "Saque realizado com sucesso!"

        elif valor <= (self._saldo + (self._limite_adicional - self._limite_usado)):
            valor_negativo = valor - self._saldo
            self._limite_usado += valor_negativo
            self._saldo = 0
            return "Saque realizado com sucesso com o uso do limite_adicional."

        else:
            return "O saque não pôde ser realizado."

    def depositar(self, valor: float):
        return super().depositar(valor)


class ContaPoupanca(Conta):
    """Classe do tipo conta poupança. A classe herda da classe Conta."""

    def __init__(self, agencia: int, numero_conta: int, saldo: float = 0) -> None:
        super().__init__(agencia, numero_conta, saldo)

    def sacar(self, valor: float):
        if valor <= 0:
            return "Insira um valor válido."

        elif valor <= self._saldo:
            self._saldo -= valor
            return "Saque realizado com sucesso!"

        else:
            return "O saque não pôde ser realizado."

    def depositar(self, valor: float):
        return super().depositar(valor)

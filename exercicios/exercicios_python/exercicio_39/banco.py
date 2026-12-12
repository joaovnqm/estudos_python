# Classe Banco. Possui autenticação de contas.
import exercicios.exercicios_python.exercicio_39.conta as conta
import exercicios.exercicios_python.exercicio_39.cliente as cliente


class Banco:
    def __init__(
        self,
        agencias: list[int] | None = None,
        clientes: list[cliente.Cliente] | None = None,
        contas: list[conta.Conta] | None = None,
    ) -> None:
        self.agencias = agencias or []
        self.clientes = clientes or []
        self.contas = contas or []

    def _checa_agencia(self, conta) -> bool:
        if conta.agencia in self.agencias:
            return True

        return False

    def _checa_cliente(self, cliente) -> bool:
        if cliente in self.clientes:
            return True

        return False

    def _checa_conta(self, conta) -> bool:
        if conta in self.contas:
            return True

        return False

    def _checa_se_conta_e_do_cliente(self, cliente, conta):
        if conta is cliente.conta:
            return True

        return False

    def autenticar(self, cliente, conta):
        return self._checa_agencia(conta) and \
            self._checa_cliente(cliente) and \
            self._checa_conta(conta) and \
            self._checa_se_conta_e_do_cliente(cliente, conta)

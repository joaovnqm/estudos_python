# Exercício 52 - Usando a biblioteca threading - Baseado na aula do curso do professor Otávio Miranda.
from time import sleep
from threading import Thread, Lock


# Essa é uma forma de criar threads.
class MeuThread(Thread):
    def __init__(self, texto: str, tempo: int):
        self.texto = texto
        self.tempo = tempo

        super().__init__()

    def run(self):
        sleep(self.tempo)
        print(self.texto)


t1 = MeuThread('Thread 1', 2)
t1.start()

t2 = MeuThread('Thread 2', 3)
t2.start()

t3 = MeuThread('Thread 3', 5)
t3.start()

for i in range(10):
    print(i)
    sleep(1)


# Essa é outra forma de criar threads.
def vai_demorar(texto: str, tempo: int):
    sleep(tempo)
    print(texto)


t = Thread(target=vai_demorar, args=('Essa é uma outra forma de criar threads.', 1))
t.start()

while t.is_alive():
    print('Esperando a thread.')
    sleep(2)

print('Thread acabou!')


# Aplicando em um exmplo.
class Ingresso:
    def __init__(self, estoque: int):
        self.estoque = estoque
        self.lock = Lock()

    def comprar(self, quantidade: int):
        self.lock.acquire()
        if self.estoque < quantidade:
            print('Não temos ingressos suficientes.')
            self.lock.release()
            return

        sleep(1)

        self.estoque -= quantidade
        print(f'Você comprou {quantidade} ingressos. Ainda temos {self.estoque}')

        self.lock.release()


if __name__ == '__main__':
    ingressos = Ingresso(10)

    for i in range(1, 20):
        t = Thread(target=ingressos.comprar, args=(i,))
        t.start()

    print(ingressos.estoque)

# Exercício 54 - Usando o deque da biblioteca collections - Baseado na aula do curso do professor
# Otávio Miranda.
from collections import deque


# Listas ao estilo LIFO. -> O(1)
lista = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
lista.append(10)
lista.append(11)
ultimo_removido = lista.pop()
print('O último número removido foi o: ', ultimo_removido)
print('A lista atual é: ', lista)

# Listas ao estilo FIFO (terrível para listas) -> O(n)
nova_lista = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
nova_lista.insert(0, 10)
nova_lista.insert(0, 11)
primeiro_removido = nova_lista.pop(0)
print('O primeiro número removido foi o: ', primeiro_removido)
print('A lista atual é: ', nova_lista)

# É ideal usar o deque quando precisar remover elementos do início da lista.
fila_correta: deque[int] = deque()
fila_correta.append(3)
fila_correta.append(4)
fila_correta.append(5)
fila_correta.appendleft(0)
fila_correta.appendleft(1)
fila_correta.appendleft(2)
print(fila_correta)
fila_correta.pop()
fila_correta.popleft()
print(fila_correta)

# Exercício 47 - Usando a biblioteca random - Baseado na aula do curso do professor Otávio Miranda.
import random


# Usando o random.randrange(início, fim e o passo).
r_range = random.randrange(1, 10)
print(r_range)

# Usando o random.randint(início, fim).
r_int = random.randint(1, 10)
print(r_int)

# Usando o random.uniform(início, fim) para gerar um número flutuante.
r_uniform = random.uniform(1, 10)
print(r_uniform)

# Já o random.shuffle(sequência mutável) embaralha a lista original.
nomes = ['João', 'Anderson', 'Ana', 'James']
random.shuffle(nomes)
print(nomes)

# O random.sample(iterável, k=N) escolhe N elementos do iterável e retorna outro sem repetir.
novos_nomes = random.sample(nomes, 2)
print(novos_nomes)

# O random.choice(iterável) escolhe um elemento.
um_nome = random.choice(nomes)
print(um_nome)

# O random.choices(iterável, k=N) escolhe N elementos da lista podendo repetir.
mais_nomes = random.choices(nomes, k=2)
print(mais_nomes)

# Usando uma seed no random. (O random trabalha com números pseudoaleatórios).
# Nesse caso há uma previsibilidade dos resultados.
random.seed(0)

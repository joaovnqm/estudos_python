# Exercício 42 - Usando a biblioteca calendar - Baseado na aula do curso do professor Otávio Miranda.
import calendar
import locale


# Aplicando localização ao programa.
locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')
print(locale.getlocale())

# Imprimindo um calendário no terminal.
print(calendar.calendar(2026))

# Coletando a informação do último dia do mês.
numero_primeiro_dia, ultimo_dia = calendar.monthrange(2026, 5)
print(calendar.monthrange(2026, 5))

# Enumerando os dias de uma semana.
print(list(enumerate(calendar.day_name)))

# Retornando o dia da semana de uma data específica.
print(calendar.day_name[numero_primeiro_dia])

# Montando um calendário de um mês de semana em semana.
for week in calendar.monthcalendar(2026, 12):
    for day in week:
        if day == 0:
            continue

        print(day)

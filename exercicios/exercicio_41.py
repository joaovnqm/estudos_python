# Exercício 41 - Usando a biblioteca datetime - Baseado na aula do curso do professor Otávio Miranda.
from datetime import datetime, timedelta
from pytz import timezone
from dateutil.relativedelta import relativedelta

# Colocando a data e a hora de forma direta.
data_1 = datetime(2026, 12, 1, 11, 56, 37, tzinfo=timezone('America/Recife'))

# Representando a data e a hora em formatos.
data_str_data = '2026-12-01 12:00:00'
data_str_formato = '%Y-%m-%d %H:%M:%S'
data_2 = datetime.strptime(data_str_data, data_str_formato)

data_str_data_brasil = '01/12/2026 12:14:29'
data_str_formato_brasil = '%d/%m/%Y %H:%M:%S'
data_3 = datetime.strptime(data_str_data_brasil, data_str_formato_brasil)

# Salvando a hora e a data atual em uma variável.
data_4 = datetime.now(timezone('America/Recife'))
data_5 = datetime.now(timezone('Asia/Tokyo'))

# Salvando datas através do timestamp. (Era Unix)
data_6_timestamp = datetime.now().timestamp()
data_6 = datetime.fromtimestamp(data_6_timestamp)

# Somando tempo à data com o delta.
data_inicio = datetime.strptime('28/05/2004 12:21:00', data_str_formato_brasil)
data_fim = datetime.strptime('28/05/2026 12:45:00', data_str_formato_brasil)
delta = timedelta(days=50, hours=2)
delta = relativedelta(data_fim, data_inicio)

# Formatando datas para o padrão brasileiro.
data_1_formatada = data_1.strftime(data_str_formato_brasil)
data_1_apenas_ano = data_1.strftime('%Y'), data_1.year

# Fazendo o print das datas
print(data_1)
print(data_2)
print(data_3)
print(data_4)
print(data_5)
print(data_6_timestamp)
print(data_6)
print(data_inicio + delta)
print(data_inicio - delta)
print(data_inicio + relativedelta(second=50, minutes=10))
print(delta)
print(data_1_formatada)
print(data_1_apenas_ano)

# Agora, fazendo o exercício proposto.
valor_total = 1_000_000
data_inicial_emprestimo = datetime(2026, 12, 10)
tempo_delta_emprestimo = relativedelta(years=5)
data_final_emprestimo = data_inicial_emprestimo + tempo_delta_emprestimo
data_parcelas = []
data_parcela = data_inicial_emprestimo
while data_parcela < data_final_emprestimo:
    data_parcelas.append(data_parcela)
    data_parcela += relativedelta(months=1)

numero_parcelas = len(data_parcelas)
valor_parcela = valor_total / numero_parcelas

for data in data_parcelas:
    print(data.strftime('%d/%m/%Y'), f'R${valor_parcela:,.2f}')

print(
    f'Você pegou R${valor_total:,.2f} para pagar em {tempo_delta_emprestimo.years} anos '
    f'({numero_parcelas} meses) em parcelas de R${valor_parcela:,.2f}'
)

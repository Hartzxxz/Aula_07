lista_vendas = []

for l in range(10):
    valor = float(input('Valor da venda: '))
    lista_vendas.append(valor)

print(f'Vendas registradas: {lista_vendas}')

META = 1000
META_MINIMA = 700


for l in lista_vendas:
    if l >= META:
        print(f'Venda de R$ {l} - Meta atingida.')
    elif l >= META_MINIMA:
        print(f'Venda de R$ {l} - Próximo da meta.')
    else:
        print(f'Venda de R$ {l} - Muito abaixo da meta.')

print('Encerrando programa.')
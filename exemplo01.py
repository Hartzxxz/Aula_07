lst_vazia_meses = []  # lista vazia.
lst_meses = ['janeiro', 'Fevereiro', 'Março', 'Abril', 'Maio', 'junho']

print(lst_meses[0])   # Primeiro.
print(lst_meses[2])   # Índice 2 (terceiro elemento).
print(lst_meses[-1])  # Último (-2 penúltimo etc).


# Fatiamento.
print(lst_meses[2:])# Imprime a partir do indice 2 ate o final.
print(lst_meses[:3])# ""Do inicio ao (3-1)
print(lst_meses[2:4])# Imprime a partir do indice 2 e termina no indice 4


# print(lst_vazia_meses).
print(lst_meses)

#for in lista
for l in lst_meses:
    print(l)
pessoas_vazia = {}

pessoa = {}
pessoa['Nome'] = 'João'
pessoa['Idade'] = 25
pessoa['Cidade'] = 'Niteroi'
print(pessoa)

# Acessando Uma Chave
print(pessoa['Cidade'])

# Alterando o valor
pessoa['Idade'] = 26
print(pessoa)

# Chave Nova
pessoa['Profissao'] = 'Programador'
print(pessoa)

# Deletando uma chave
del pessoa ['Cidade']
print(pessoa)

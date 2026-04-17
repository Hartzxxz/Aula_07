livros = []

for l in range(10):
    print(f'---- Livro {l+1} ----')

    livro = {}

    livro['Titulo'] = input('Nome do livro: ')
    livro['Autor'] = input('Nome do autor: ')
    livro['Ano'] = int(input('Ano de Publicação: '))
    livro['Genero'] = input('Gênero do Livro: ')
    livro['Numero de Paginas'] = int(input('Número de páginas: '))

    livros.append(livro)  # adiciona o dicionário na lista
    print('Livro cadastrado\n')

# Exibindo os livros cadastrados a partir de 2020
for l in livros:
    if l['Ano'] >= 2020:
        #print(l)
        print(f'Nome do livro: {l{'nome'}'}')
        print(f'Ano: {l{'nome'}'}')
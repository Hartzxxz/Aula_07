list_produto = ['Notebook','Mouse','teclado','monitor']

for p in list_produto:
    print(p)

list_produto[0] = 'Pc'
print(f'Alterar o Primeiro elemento {list_produto}')

list_produto.append('WebCam')
print(f'produto adicionado {list_produto}')

list_produto.remove('monitor')
print(f'Produto Removido {list_produto}')
print(list_produto)

list_produto.pop()# Remove o ultimo
print(f'Remove o ultimo {list_produto}')
print(list_produto)

del list_produto[0]
print(f'Remove Pela Posiçâo {list_produto}')
print(list_produto)
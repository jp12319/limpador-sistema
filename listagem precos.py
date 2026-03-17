lista = []

while True:
    preco = float(input('Digite o preço do produto (ou -1 para sair): '))
    
    # O break tem que vir IMEDIATAMENTE após a leitura do preço
    if preco < 0:
        break
        
    lista.append(preco)

# TUDO DAQUI PARA BAIXO ESTÁ FORA DO WHILE (na margem esquerda)
print("\n--- RESUMO DA COMPRA ---")

# Verificamos se a lista não está vazia para não dar erro no max/min
if len(lista) > 0:
    busca = float(input('Digite o preço do produto que deseja buscar: '))
    
    if busca in lista:
        print(f'Achei o preço {busca} na lista!')
    else:
        print(f'O preço {busca} não está na lista!')

    # Note: usamos 'lista' dentro das funções, não 'preco'
    print(f'O preço mais caro é: R$ {max(lista):.2f}')
    print(f'O preço mais barato é: R$ {min(lista):.2f}')
    print(f'A soma dos preços é: R$ {sum(lista):.2f}')
    print(f'O total de itens no carrinho é: {len(lista)}')
else:
    print("Nenhum produto cadastrado.")

lista = []
while True:
    convidado= input('Digite o nome do convidado: ')
    lista.append(convidado)
    continuar = input('Deseja continuar? (s/n) ').lower()
    if continuar != 's':
        break
    busca = input('Digite o nome do convidado que deseja buscar: ')
    if busca in lista:
        print(f'Achei o nome "{busca}" na lista!')
    else:
        print(f'O nome "{busca}" não esta na lista!')
    print(f'Total de convidados: {len(lista)}')
    
    
familia = []
while True:
    parente = input('Digite o nome do parente (ou fim para sair): ')
    if parente.lower() == 'fim':
        break
    familia.append(parente)
    busca= input('Digite o nome do parente que deseja buscar: ')
    if busca in familia:
        print(f'Achei o nome "{busca}" na lista!')
    else:
        print(f'O nome "{busca}" não esta na lista!')
print(f'A sua família tem {len(familia)} e o primeiro nome da lista é: {familia[0]}')

    
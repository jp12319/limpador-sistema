letras = []
while True:
    nova_letra = input('Digite uma letra: ')
    letras.append(nova_letra)
    continuar = input('Deseja continuar? (s/n) ').lower()
    if continuar != 's':
        break
    busca = input('Digite a letra que deseja buscar: ')
    if busca in letras:
        print(f'Achei a letra "{busca}" na lista!')
    else:
        print(f'A letra "{busca}" não esta na lista!')
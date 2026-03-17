#for i in range(2, 50+1, 2):
    #print(i)
pares = []
while True:
    n=int(input('Digite um numero ou 0 para sair: '))
    if n == 0:
        break
    if n % 2 == 0:
        pares.append(n)
        print(f'O numero {n} é par e foi salvo!')
    else:  print(f'O numero {n} é ímpar e não foi salvo!')
print(f'Você encontrou {len(pares)} numeros pares.')
print(f'Os numeros pares encontrados foram: {pares}')

    
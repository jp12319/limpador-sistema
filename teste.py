lista = []

while True:
    # Tudo que estiver com esse espaço (Tab) faz parte do loop
    nota = float(input('Digite uma nota: '))
    lista.append(nota)
    
    continuar = input('Deseja continuar? (s/n) ').lower()
    
    # O break PRECISA estar aqui dentro para parar o loop
    if continuar != 's':
        break

# AGORA SAÍMOS DO LOOP (Repare que voltamos para a margem esquerda)
print("\n--- Cadastro Finalizado ---")

busca = float(input('Digite a nota que deseja buscar: '))

if busca in lista:
    print(f'Achei a nota {busca} na lista!')
else:
    print(f'Não achei a nota {busca} na lista!')

# Cálculo final
if len(lista) > 0:
    media = sum(lista) / len(lista)
    print(f'A média das {len(lista)} notas é: {media:.2f}')


            
continuar = 'S'
media = 0 
maior = 0
menor = 0
cont = 0
confirmar = 'S' in continuar
while confirmar == True: 
    num = int(input('Digite um numero: '))
    continuar = str(input('Quer continuar? [S/N] ')).strip().upper()
    confirmar = 'S' in continuar
    media += num
    if cont == 0:
        maior = num
        menor = num
    elif cont != 0:
        if num > maior:
            maior = num
        elif  num < menor:
            menor = num
    cont += 1
print(f'O maior numero foi {maior}')
print(f'O menor numero foi {menor}')
print(f'A media é {media / cont}')

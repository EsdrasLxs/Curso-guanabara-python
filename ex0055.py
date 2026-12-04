cont = 0
menor = 1000000000
for c in range(0, 5):
    peso = float(input('Qual peso? '))
    if peso > cont:
        cont = peso
    if peso < menor:
        menor = peso
print(f'O maior peso é {cont}')
print(f'O menor peso é {menor}')

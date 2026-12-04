num = int(input('Digite um numero: '))
fatorial = num
print(f'Fatorial de {num} é igual a ...')
if num == 0:
    print(1)
else:
    while fatorial != 1:
        fatorial -= 1
        num = num * fatorial
    print(f'{num}')

import math
num = int(input('Digite um numero inteiro: '))
raiz = int(math.sqrt(num))
print(f'raiz quadrada de {num}: {int(raiz)}')
resto = 'p'
if num == 1:
    print(f'{num} não é primo')
elif raiz < 2: 
    print(f'{num} é primo')
elif raiz >= 2:
    for c in range(2, raiz + 1):
        print(f'O resto da divisão de {num} e {c}: {num % c}')
        resto = resto + str(num % c)
    restocerto = resto.find('0')
    if restocerto == -1:
        print(f'{num} é primo')
    else:
        print(f'{num} não é primo')

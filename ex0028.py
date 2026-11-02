import random
num = random.randrange(0,6)
num2 = int(input('Escreva uma numero de 1 a 5: '))
print(f'O numero que a maquina escolheu foi {num} o seu foi {num2}')
if num == num2:
    print('Parabens! você descobriu o numero que a maquina pensou')
else:
    print('Que pena!! Voce nao descobriu o numero que a maquina pensou. Tente Novamente!')

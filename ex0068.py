import random
cont = 0
while True:
    num = int(input('Escolha um numero de 0 a 10:  ')) 
    escolha = str(input('Par ou Impar? ')).upper().strip()[0]
    robo = random.randint(0, 10)
    if escolha == 'P':
        print(f'Então o robo é Impar, ele jogou {robo}')
    elif escolha == 'I':
        print(f'Então o robô é par, ele jogou {robo}')
    verdade = num + robo
    if verdade % 2 == 0:
        verdade = 'P'
    elif verdade % 2 != 0:
        verdade = 'I'
    if escolha != verdade:
        break
    elif escolha == verdade:
        cont += 1
        print(f'Deu {verdade}, você ganhou!!!')
print(f'Deu {verdade}. Vocé perdeu :(. Você teve {cont} vitorias consecutivas.')

import random 
c = 0
numrobo = random.randint(1, 10)
numhuman = int(input('Digite um numero inteiro de 1 a 10: '))
while numrobo != numhuman:
    c += 1
    if numhuman > numrobo:
        print('Menos!!!')
    elif numhuman < numrobo:
        print('Mais!!!')
    print(f'Você errou!')
    numhuman = int(input('Tente novamente! Digite outro numero: '))     
    
    
print(f'Parabens!! Você acertou!! os dois pensaram no numero {numrobo}')
print(f'Numero de tentativas: {c + 1}')

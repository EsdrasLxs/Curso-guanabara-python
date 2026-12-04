xc = 0
adicao = 0
num = 0
while c != 999:
        c = int(input('Digite um numero: '))
        if c != 999:
            adicao += c
            num += 1

print(f'A soma desses numeros é igual a {adicao}')
print(f'{num} numeros foram digitados')

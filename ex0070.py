c = False
total = 0
mil = 0
menor = 0
cont = 0
while True:
    nome = str(input('Qual o nome do produto? '))
    preco = float(input('Qual o preço do produto? R$ '))
    c = False
    while c == False:
        continuar = str(input('Quer Continuar? [Sim/Não] ')).upper().strip()[0]
        c = continuar in 'SN'
    total += preco 
    if preco > 1000:
        mil += 1 
    if cont == 0:
        menor = preco
        nome2 = nome
    if preco < menor:
        menor = preco
        nome2 = nome
    cont += 1
    if continuar == 'N':
        break
print(f'O total gasto foi R$ {total}')
print(f'{mil} produtos custam mais de mil')
print(f'O produto mais barato é o {nome2}, e ele custa R$ {menor}')

valor = int(input('Qual valor sera sacado? R$ '))
while True:
    if valor >= 50:
        nota50 = int(valor / 50)
        restante = valor - (nota50 * 50)
        print(f'{nota50} notas de R$50')
        if restante == 0:
            break
        elif restante != 0:
            valor = restante
    if valor >= 20:
        nota20 = int(valor / 20)
        restante = valor - (nota20 * 20)
        print(f'{nota20} de R$ 20')
        if restante == 0:
            break
        elif restante != 0:
            valor = restante
    if valor >= 10:
        nota10 = int(valor / 10)
        restante = valor - (nota10 - 10)
        print(f'{nota10} notas de R$ 10')
        if restante == 0:
            break 
        elif restante != 0:
            valor = restante
    if valor < 10:
        print(f'{valor} nota de R$ 1')
    break

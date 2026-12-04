num1 = float(input('Digite um numero: '))
num2 = float(input('Digite outro numero: '))
opcao = 0
while opcao != 5:
    print('[1] Somar')
    print('[2] Multiplicar')
    print('[3] Maior')
    print('[4] Novos numeros')
    print('[5] Sair do Programa')
    opcao = int(input('Digite a opcao de sua escolha: '))

    if opcao == 1:
        soma = num1 + num2
        print(f'A soma de {num1} mais {num2} é igual a {num1 + num2}')
    if opcao == 2:
        print(f'{num1} multiplicado por {num2} é igual a {num1 * num2}')
    if opcao == 3:
        if num1 > num2:
            print(f'{num1} é maior que {num2}')
        elif num2 > num1:
            print(f'{num2} é maior que {num1}')
        elif num1 == num2:
            print(f'Os dois numeros sao iguais')
    if opcao == 4: 
        num1 = float(input('Digite um numero: '))
        num2 = float(input('Digite outro numero: '))

print('Programa encerrado')

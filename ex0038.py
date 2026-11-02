num1 = float(input('Digite um numero: '))
num2 = float(input('Digite outro numero: '))
print(f'Primeiro valor: {num1}, Segundo valor: {num2} ')
if num1 > num2:
    print('O primeiro valor é maior ')
elif num2 > num1:
    print('O segundo valor é maior')
else: 
    print('Não existe valor maior, os dois são iguais')

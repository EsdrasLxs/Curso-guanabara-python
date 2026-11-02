sal = float(input('Qual o Salario do funcionario? '))
if sal > 1250:
    por = 0.10 * sal
    print(f'Como seu salario é maior que R$ 1.250 você ganha um aumento de dez por cento de R$ {sal} fica R$ {sal + por}')

else:
    por = 0.15 * sal
    print(f'Como seu Salario é menor que R$ 1.250 você ganha um aumento de Quinze Porcento de R$ {sal} fica R$ {sal + por}')

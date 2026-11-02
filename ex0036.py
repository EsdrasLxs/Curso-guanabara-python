casa = float(input('Qual o valor da casa? '))
sal = float(input('Qual é o salario do comprador? '))
anos = int(input('Em quantos anos será pago? '))
jur = anos * 0.4
jrc = casa + jur
porc = sal * 0.30
parc = (jrc / anos) / 12
if parc > porc:
    print(f'Com seu financiamento de {anos} ano,  seu salario de R$ {sal}, as parcelas de R$ {parc:.2f} são maiores que 30% do seu salario. Financiamento Negado!!')
else:
    print(f'Com seu financiamento de {anos} anos, seu salario de R$ {sal}, as  parcelas de R$ {parc:.2f} são 30% ou menos do seu salario. Emprestimo Aprovado ')

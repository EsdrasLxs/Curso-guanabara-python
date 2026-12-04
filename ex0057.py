sexo = str(input('Qual é o seu sexo? ')).upper()
analise = sexo in 'FM'
while analise == False:
    sexo = str(input('Digite o seu sexo novamente: ')).upper()
    analise = sexo in 'FM'
if sexo == 'F':
    print('Seu sexo é feminino')
elif sexo == 'M':
    print('Seu sexo é masculino')

contidade = 0
contmasc = 0
contidadefem = 0
while True:
    idade = int(input('Qual idade? '))
    ve = False
    while ve == False:
        sexo = str(input('Qual o sexo? [M/F]')).upper().strip()[0]
        ve = sexo in 'FM'    
    v = False
    while v == False:
        continuar = str(input('Quer continuar? [S/N]')).upper().strip()
        v = continuar in 'SN'
    if idade > 18:
      contidade += 1
    if sexo == 'M':
        contmasc += 1
    if sexo == 'F' and idade < 20:
        contidadefem += 1
    if continuar == 'N':
        break
print(f'Há {contidade} pessoas com mais de 18 anos')
print(f'Há {contmasc} pessoas do sexo masculino')
print(f'Há {contidadefem} pessos do sexo feminino com menos de 20 anos')

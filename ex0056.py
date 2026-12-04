media = 0
velho = 0
menor = 0
for c in range(0, 4):
    nome = str(input('Qual o nome? '))
    idade = int(input('Qual idade? '))
    sexo = int(input('Qual o sexo? [1] Feminimo [2] Masculino  '))
    media += idade
    if sexo == 2:
        if idade > velho:
            velho = idade
            nome2 = nome
    if sexo == 1:
        if idade < 20:
            menor += 1
print(f'A media de idade é {media / 4}')
print(f'A homem mais velho tem {velho}, o nome dele é {nome2}')
print(f'{menor} mulheres tem menos de 20 anos')

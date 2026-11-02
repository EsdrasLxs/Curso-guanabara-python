from datetime import datetime
atual = datetime.now()
print(atual)
menor = 0
idade = 0
for c in range(0, 7):
    ano = int(input('Qual ano você nasceu? '))
    maior = atual.year - ano
    print(f'{maior} anos')
    if maior < 18:
        menor += 1
    elif maior >= 18:
        idade += 1
print(f'{menor} pessoas ainda nao atingiram a maioridade')
print(f'{idade} pessoas já atingiram a maioridade')

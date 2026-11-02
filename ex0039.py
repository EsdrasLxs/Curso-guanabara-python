from datetime import datetime
agora = datetime.now()
idade = int(input('Em que ano vocé nasceu? '))
anoatual = agora.year - idade
if anoatual == 18:
    print(f'Vocé nasceu no ano de {idade} e tem {anoatual}')
    print('Vocé esta na idade para se alistar!')
    print('Aliste-se')
elif anoatual > 18:
    print(f'Você nasceu no ano de {idade} e tem {anoatual}')
    print('A idade de se alistar já passou!')
    print(f'O alistamento era para ter sido feito ha {anoatual - 18} anos em {agora.year - (anoatual - 18)}')
else:
    print('O ano de alistamento ainda não chegou!')
    print(f'Faltam {18 - anoatual} anos')
    print(f'Vai ser no ano de {agora.year + (18 - anoatual)}')

from datetime import datetime
ano = int(input('Em que ano você nasceu? '))
agora = datetime.now()
anoatual = agora.year - ano
if anoatual <= 9:
    print('MIRIM')
elif anoatual <= 14:
    print('INFANTIL')
elif anoatual <= 19:
    print('JUNIOR')
elif anoatual <= 20:
    print('SÊNIOR')
else:
    print('MASTER')

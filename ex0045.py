import random
joken = random.choice(['Pedra', 'Papel', 'Tesoura'])
po = str(input('Pedra, Papel ou Tesoura? ')).capitalize()
print(f"""Maquina: {joken}
          Vocé: {po}""")
if joken == 'Pedra': 
    if po == 'Papel':
        print('A maquina jogou Pedra e você jogou Papel. Parabens, Você ganhou!!')
    elif po == 'Tesoura':
        print('A maquina jogou Pedra e você jogou Tesoura. Infelizmente você perdeu!! :(')
    elif po == 'Pedra':
        print('A maquina jogou Pedra e você jogou Pedra. Empate!!!')
if joken  == 'Papel':
    if po == 'Tesoura':
        print('A maquina jogou Papel e você jogou Tesoura. Parabens, você ganhou.')
    elif po == 'Pedra':
        print('A maquina jogou Pedra, você jogou Papel. Vocé perdeu!! :(')
    elif po == 'Papel':
        print('Os dois jogaram Papel, é um empate!!')
if joken == 'Tesoura':
    if po == 'Pedra':    
        print('A maquina jogou Tesoura, você jogou Pedra. Paraben!! Você ganhou!')
    elif po == 'Papel':
        print('A maquina jogou Tesoura, Você jogou Papel. Você perdeu! :(')
    elif po == 'Tesoura':
        print('Os dois jogaram Tesoura. É um empate!!')

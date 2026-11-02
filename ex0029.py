km = float(input('Qual a velocidade do seu carro? '))
if km > 80:
    print('Você foi multado por esta acima do limite de 80km por hora!')
    multa = km - 80
    multaa = multa * 7 
    print(f'O valor da multa é R$ {multaa}')
else: 
    print('Você está dentro do limite de velocidade!')

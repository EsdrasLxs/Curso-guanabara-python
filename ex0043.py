peso = float(input('Qual é o seu peso: '))
altura = float(input('Qual é a sua Altura: '))
imc = peso / (altura ** 2)
print(f'Seu IMC é de {imc:.2f}')
if imc < 18.5:
    print('Abaixo do peso')
elif 18.5 <=  imc < 25:
    print('Peso Ideal')
elif 25 <= imc < 30:
    print('Sobrepeso')
elif 30 <= imc < 40:
    print('Obesidade')
else: 
    print('Obesidade Morbida')

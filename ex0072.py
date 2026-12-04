extenso = 'Zero', 'Um', 'Dois', 'Três', 'Quatro', 'Cinco', 'Seis', 'Sete', 'Oito', 'Nove', 'Dez', 'Onze', 'Doze', 'Treze', 'Quatorze', 'Quinze', 'Dezesseis', 'Dezessete', 'Dezoito', 'Dezenove', 'Vinte'
escolha = "S"
while True:
    if escolha == "S":
        num = int(input('Qual numero? '))
        if num > 20 or num < 0:
            num = int(input('Tente Novamente! Qual numero? '))
        print(f'O numero escolhido foi {extenso[num]}')
        escolha = str(input("Quer contiuar? ")).upper()[0]    
    elif escolha == "N":
        break

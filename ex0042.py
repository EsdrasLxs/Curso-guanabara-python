reta1 = float(input('Qual o comprimento da primeira reta? '))
reta2 = float(input('Qual o comprimento da segunda reta? '))
reta3 = float(input('Qual o comprimento da terceira reta? '))
if reta1 < (reta2 + reta3) and reta2 < (reta1 + reta3) and reta3 < (reta1 + reta2): 
    print('Pode formar um triangulo')

    if reta1 == reta2 and reta2 == reta3:
        print('É um triangulo Equilatero') 

    elif reta1 == reta2 or reta2 == reta3 or reta1 == reta3:
        print('É um triangulo Isóceles') 

    else:
        print('É um triangulo Escaleno')
else:
    print('Não pode formar um triangulo')

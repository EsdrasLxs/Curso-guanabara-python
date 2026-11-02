num1 = int(input('Digite um numero: '))
num2 = int(input('Digite outro numero: '))
num3 = int(input('Digite outro numero: '))
if num1 > num2:
    if num1 > num3:
        print(f'O maior é {num1}')
if num2 > num1:
    if num2 > num3:
        print(f'O maior é {num2}')
if num3 > num1:
    if num3 > num2:
        print(f'O maior é {num3}')
if num1 < num2:
    if num1 < num3:
        print(f'O menor é {num1}')
if num2 < num1:
    if num2 < num3:
        print(f'O menor é {num2}')
if num3 < num1:
    if num3 < num2:
        print(f'O menor é {num3}')
if num1 == num2:
    if num1 > num3:
        print(f'O maior é {num1}')
    else:
        print(f'O menor é {num1}')
if num2 == num3:
    if num2 > num1:
        print(f'O maior é {num2}')
    else:
        print(f'O menor é {num2}')
if num3 == num1:
    if num3 > num2:
        print(f'O maior é {num3}')
    else:
        print(f'O menor é {num3}')

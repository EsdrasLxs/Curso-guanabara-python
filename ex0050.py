sum = 0
for c in range(0, 6):
    num = int(input('Digite um numero inteiro: '))
    if num % 2 == 0:
        sum += num

print(f"a soma de todos os valores pares é {sum}") 

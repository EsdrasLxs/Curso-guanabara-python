num = int(input('Digite um numero: '))
print(f'{num}! = {num}', end="")
if num == 0:
    print
for c in range(num - 1, 0, -1):
    print(f' x {c}', end="")
    num = num * c
print(f' = {num}', end="")

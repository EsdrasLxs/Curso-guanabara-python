while True:
    n = int(input('Digite o numero da tabuada que voce deseja: '))
    if n < 0:
        break
    for c in range(0, 11):
        print(f'{n} X {c} = {n * c}')
print(f'{'X' * 10} PROGRAMA ENCERRADO {'X' * 10}')

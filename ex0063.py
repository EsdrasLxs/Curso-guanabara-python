num2 = int(input('Digite o numero de termos que voce quer: '))
c = 0
fibo = 0
fibo2 = 1
seq = 0
while c < num2:
    print(fibo)
    seq = fibo + fibo2
    fibo = fibo2
    fibo2 = seq
    c += 1


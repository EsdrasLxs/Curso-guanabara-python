termo = int(input('Digite o primeiro termo: '))
razao = int(input('Digite a razão: '))
c = 1
while c <= 10:
    print(termo) 
    termo += razao 
    c += 1
mais = 1
while mais > 0:
    mais = int(input('Quantos termos você vai querer? '))
    c = 0
    while c < mais:
        print(termo)
        termo += razao
        c += 1
print('Programa Finalizado')

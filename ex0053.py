frase = str(input('Digite uma frase: ')).lower()
space = frase.count(' ')
contra = frase[::-1]
if space == 0:
    if contra == frase:
        print(f'A Frase {frase} é um palindromo: {contra}')
    elif contra != frase:
        print(f'A Frase {frase} não é um palindromo: {contra}')
else:
    fr = frase.split()        
    fa = ''.join(fr)
    contra2 = contra.split()
    contra3 = ''.join(contra2)
    if contra3 == fa:
        print(f'A frase {frase} é um palindromo: {contra}')
    
    elif contra3 != fa:
        print(f'A frase {frase} não é um palindromo: {contra}')

frase = input('Digite uma frase: ').upper().strip()
print(f'A letra A aparece {frase.count('A')} vezes nessa frase')
print(f'A letra A aparece pela primeira vez na posicão: {frase.find('A')+ 1}')
print(f'A letra A aparece pela ultima vez na posicão: {frase.rfind('A')+ 1}')

km = float(input('Quantos Km vai ser a viagem? '))
if km <= 200:
     cal = km * 0.50
     
else:
     cal = km * 0.45
     
print(f'O preço da passagem é R$ {cal}')

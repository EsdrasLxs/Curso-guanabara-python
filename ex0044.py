valor = float(input('Qual o valor do produto? '))
forma = int(input("""Qual sera a forma de pagamento? 
[1] Debito ou Cheque [2] Credito """))
if forma == 1:
    desc = (10 * valor) / 100
    print(f"""Por ser debito/pix você ganhou um desconto de dez porcento.
    O valor original de R$ {valor} ficou R$ {valor - desc}""")
else:
    vezes = int(input("""Em Quantas vezes? 
    [1] A vista 
    [2] Em até 2 vezes no cartão 
    [3] 3 vezes ou mais """))
    if vezes == 1:
        desc = (5 * valor) / 100
        print(f"""        Por ser a vista no credito 
        você ganhou um desconto de 5 porcento.
        O valor original de R$ {valor} ficou R$ {valor - desc}""")
    elif vezes == 2:
        print(f'        Valor: R$ {valor}')
    else:
        jur = (20 * valor) / 100
        print(f"""        Em compras de tres vezes ou mais 
        juros de 20% são adicionados.
        De R$ {valor} ficou R$ {valor + jur}""")

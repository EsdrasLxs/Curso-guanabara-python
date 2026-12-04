tabela = "Flamengo", "Palmeiras", "Cruzeiro", "Fluminense", "Bahia", "Athletico-MG", "Santos", "Bragantino", "Vasco", "Atletico-MG", "São Paulo", "Corinthians", "Coritiba", "Vitoria", "Mirassol", "Gremio", "Botafogo", "Internacional", "Remo", "Chapecoense"
print(f"Os 5 primeiros colocados do Brasileirão são {tabela[0]}, {tabela[1]}, {tabela[2]}, {tabela[3]}, {tabela[4]}")
print(f"Os 4 ultimos colocados do Brasileirão são {tabela[16]}, {tabela[17]}, {tabela[18]}, {tabela[19]}")
tabelaordem = sorted(tabela)
tabelf = ", ".join(tabelaordem)

print(f"Tabela em ordem alfabetica: {tabelf}")
print(f'A Chapecoense está em vigesimo lugar')

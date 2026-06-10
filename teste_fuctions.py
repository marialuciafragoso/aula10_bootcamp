from functional import carregar_csv_filtrar

arquivo_csv = "./exemplo.csv"
coluna = "cidade"
valor = "Recife"

dados = carregar_csv_filtrar(arquivo_csv, coluna, valor)
print(dados)
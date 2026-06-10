import pandas as pd

def carregar_csv_filtrar (arquivo_csv, coluna, valor):
    # Carregar o arquivo CSV em um DataFrame
    df = pd.read_csv(arquivo_csv)

    # Verificar e remover espaços vazios
    df = df.dropna()

    df_filtrado = df[df[coluna] == valor]

    return df_filtrado


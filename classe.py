import pandas as pd

class ProcessadorCsv:
    def __init__ (self, arquivo_csv):
        self.arquivo_csv = arquivo_csv
        self.df = None

    def carregar_csv (self):
        # Carrega o arquivo csv em um DataFrame
        self.df = pd.read_csv(self.arquivo_csv)

    def remover_espacos_vazios (self):
        self.df = self.df.dropna()

    def filtrar_por (self, coluna, valor):
    # Filtra colunas e valores desejados
        self.df = self.df[self.df[coluna]== valor]

    def processar (self, coluna, valor):
        self.carregar_csv()
        self.remover_espacos_vazios()
        self.filtrar_por (coluna, valor)

        return self.df
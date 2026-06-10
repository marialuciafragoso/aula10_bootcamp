from classe import ProcessadorCsv
import pandas as pd
processador = ProcessadorCsv("./exemplo.csv")

df = processador.processar("cidade", "Recife")

pd.set_option('display.max_columns', None)
print(df)


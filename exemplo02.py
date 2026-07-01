import pandas as pd  # 0:01:43.006859
import polars as pl  # 0:00:38.280228
from datetime import datetime
# pip install fastparquet # Para ler o arquivo parquet


ENDERECO_DADOS = r'./../dados/'



try:
    print('Lendo arquivo Parquet')
    inicio = datetime.now()


    # df_bolsa_familia = pd.read_parquet(ENDERECO_DADOS + 'bolsa_família.parquet')  # 0:00:03.995431
    df_bolsa_familia = pl.read_parquet(ENDERECO_DADOS + 'bolsa_família.parquet')    # 0:00:00.489838
    # print(df_bolsa_familia.head())

    df_filtrado = df_bolsa_familia.filter(pl.col('VALOR PARCELA') > 2500)
    print(df_filtrado.shape)

    # Ordenando e mostrando os 20 primeiros 
    # print(df_bolsa_familia.sort('VALOR PARCELA', descending=True).head(20))  # 0:00:02.073164


    final = datetime.now()
    print(f'\nTotal do tempo gasto {final - inicio}')



except Exception as e:
    print(f'Erro ao ler arquivo parquet {e}')
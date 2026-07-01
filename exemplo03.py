import pandas as pd  
import polars as pl 
import matplotlib.pyplot as plt
import numpy as np
from datetime import datetime



ENDERECO_DADOS = r'./../dados/'



try:
    print('Lendo arquivo Parquet')
    inicio = datetime.now()


    # Leitura Preguiçosa
    df_plano_execucao = pl.scan_parquet(ENDERECO_DADOS + 'bolsa_família.parquet')   # 0:00:00.007939

    df_bolsa_familia = df_plano_execucao.collect()
    print(df_bolsa_familia.head(10))

    # df_filtrado = df_bolsa_familia.filter(pl.col('VALOR PARCELA') > 2500)  #  0:00:00.480564
    # print(df_filtrado.shape)

    # Ordenando e mostrando os 20 primeiros 
    # print(df_bolsa_familia.sort('VALOR PARCELA', descending=True).head(20))  # 0:00:02.073164


    final = datetime.now()
    print(f'\nTotal do tempo gasto {final - inicio}')



except Exception as e:
    print(f'Erro ao ler arquivo parquet {e}')


try:
    # array
    array_valor_parcela = np.array(df_bolsa_familia['VALOR PARCELA'])
    








except Exception as e:
    print(f'Erro ao obter o Array {e}')




try:
    # import matplotlib.pyplot as plt
    # pip install matplotlib
    plt.boxplot(array_valor_parcela, vert=False)
    plt.title('Distribuição Bolsa Família')


    final = datetime.now()
    print(f'\nTotal do tempo gasto {final - inicio}')
    plt.show()

    
    


except Exception as e:
    print(f'Erro ao Plotar o Gráfico {e}')
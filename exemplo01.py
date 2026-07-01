import pandas as pd  # 0:01:43.006859
import polars as pl  
from datetime import datetime
import os


ENDERECO_DADOS = r'./../dados/'

try:
    print('Obtendo dados')
    inicio = datetime.now()

    # Lista para guardar cada arquivo que terminar com csv
    #  Esta lista que utilizamos
    lista_arquivos = []

    df_bolsa_familia = None

    # Listar os nomes dos arquivos da pasta dados
    lista_dir_arquivos = os.listdir(ENDERECO_DADOS)

    # Verifica se todos são CSVs
    for arquivo in lista_dir_arquivos:
        if arquivo.endswith('.csv'):
            lista_arquivos.append(arquivo)


    # print(lista_arquivos)
            


    # Leitura dos lista_arquivos
    for arquivo in lista_arquivos:
        df = pl.read_csv( ENDERECO_DADOS + arquivo, separator=';', encoding='iso-8859-1') # Polars

        print(df.head())


    # Concatenar (Juntar os DataFrames)
    if df_bolsa_familia is None:
        df_bolsa_familia = df
    else:
        df_bolsa_familia = pd.concat([df_bolsa_familia, df])

    
    del df

    print(f'\nArquivo {arquivo} processado com sucesso!')
    print(df_bolsa_familia.shape)
 

    df_bolsa_familia = df_bolsa_familia.with_columns(
        pl.col('VALOR PARCELA').str.replace(',','.').cast(pl.Float64)
    )

    # Salvando em arquivo Parquet
    print('\nInicializando a Gravação do Arquivo Parquet...')
    df_bolsa_familia.write_parquet(ENDERECO_DADOS + '/bolsa_família.parquet')

    print('\nArquivo Salvo com sucesso...')
    final = datetime.now()
    print(f'\nTotal do tempo gasto {final - inicio}')

except Exception as e:
    print(f'Erro ao obter os dados: {e}')
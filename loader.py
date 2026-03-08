import os
import pandas as pd

def salva_dados(df, nome_arquivo="dados_clima.csv"):
    if df is None or df.empty:
        print("Nenhum dado para salvar.")
        return

    try:
        arquivo_existe = os.path.exists(nome_arquivo)

        df.to_csv(
            nome_arquivo, 
            mode='a', #append
            index=False, 
            header=not arquivo_existe, 
            encoding='utf-8'
        )

        print(f"Dados salvos com sucesso em '{nome_arquivo}'!")

    except Exception as e:
        print(f"Erro ao salvar os dados: {e}")
 
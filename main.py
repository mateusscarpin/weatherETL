import pandas as pd
from extractor import extrai_dados
from transformer import transforma_dados
from loader import salva_dados
from analyzer import analisa_condicoes

cidades = ["Curitiba", "Londrina", "Maringá", "Cascavel", "Ponta Grossa"]

def executa_pipeline(lista_cidades):    
    lista_aux = []

    for cidade in lista_cidades:
        dados_brutos = extrai_dados(cidade) 
        if dados_brutos:
            lista_aux.append(dados_brutos)

    if not lista_aux:
        print("Nenhuma informação pôde ser extraída")
        return
    
    df_final = transforma_dados(lista_aux) 
    
    if df_final is not None:
        salva_dados(df_final)
        analisa_condicoes()
    else:
        print("Erro")

if __name__ == "__main__":
    executa_pipeline(cidades)
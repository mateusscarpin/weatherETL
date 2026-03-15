from extractor import extrair_dados
from transformer import transforma_dados
from loader import salvar_dados
from analyzer import analisar_condicoes

cidades = ["Curitiba", "Londrina", "Maringá", "Cascavel", "Ponta Grossa"]

def executar_pipeline(lista_cidades):    
    lista_aux = []

    for cidade in lista_cidades:
        dados_brutos = extrair_dados(cidade) 
        if dados_brutos:
            lista_aux.append(dados_brutos)
    
    df_final = transforma_dados(lista_aux) 
    
    if df_final is not None:
        salvar_dados(df_final)
        analisar_condicoes()
    else:
        print("Erro")

if __name__ == "__main__":
    executar_pipeline(cidades)
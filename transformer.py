import pandas as pd
from datetime import datetime

def transforma_dados(dados_entrada):
    if not dados_entrada:
        print("Transformer: Nenhum dado recebido.")
        return None

    if isinstance(dados_entrada, dict):
        dados_entrada = [dados_entrada]

    lista_processada = []

    try:
        for cidade_bruta in dados_entrada:
            info = {
                "cidade": cidade_bruta.get("name"),
                "pais": cidade_bruta.get("sys", {}).get("country"),
                "temp_celsius": cidade_bruta.get("main", {}).get("temp"),
                "umidade": cidade_bruta.get("main", {}).get("humidity"),
                "condicao": cidade_bruta.get("weather", [{}])[0].get("description"),
                "data_coleta": datetime.now().strftime("%d/%m/%Y %H:%M:%S")
            }
            lista_processada.append(info)

        df = pd.DataFrame(lista_processada)
        print("Cidades processadas com sucesso.")
        return df

    except Exception as e:
        print(f"Erro ao transformar os dados: {e}")
        return None
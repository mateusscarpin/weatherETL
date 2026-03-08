import os
import requests
from dotenv import load_dotenv

load_dotenv()
OPENWHEATER_API_KEY = os.getenv("OPENWEATHER_API_KEY")

def extrai_dados(cidade="Maringá"):
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": cidade,
        "appid": OPENWHEATER_API_KEY,
        "units": "metric",
        "lang": "pt_br"
    }

    print(f"Buscando dados para: {cidade}...")
    
    try:
        response = requests.get(url, params=params)
        response.raise_for_status() 

        return response.json()
    
    except requests.exceptions.HTTPError as http_err:
        print(f"Erro da API (Status {response.status_code}): {response.json()}")
        return None
        
    except Exception as e:
        print(f"Erro ao conectar com a API: {e}")
        return None

import pandas as pd

TEMPERATURA_LIMITE_ALTA = 30 
UMIDADE_LIMITE_BAIXA = 30

def verificar_condicoes(temperatura, umidade):
    motivos = []
    if temperatura >= TEMPERATURA_LIMITE_ALTA:
        motivos.append("Temperatura elevada")
    if umidade <= UMIDADE_LIMITE_BAIXA:
        motivos.append("Umidade baixa")
    return motivos

def analisar_condicoes(arquivo="dados_clima.csv"):
    try:
        df = pd.read_csv(arquivo)
        if df.empty:
            return

        df_novo = df.sort_values('data_coleta').groupby('cidade').tail(1)

        print(f"\n{'='*80}")
        print(f"{'CIDADE':<15} | {'TEMPERATURA':<12} | {'UMIDADE':<10} | {'STATUS EXTERNO'}")
        print(f"{'-'*80}")

        for i, linha in df_novo.iterrows():
            alerta = verificar_condicoes(linha['temp_celsius'], linha['umidade'])
            status_texto = ' e '.join(alerta) if alerta else "Condições ideais"
            temp_formatada = f"{linha['temp_celsius']:>5.1f}°C"
            umid_formatada = f"{linha['umidade']:>3.0f}%"
            
            print(f"{linha['cidade']:<15} | {temp_formatada:<12} | {umid_formatada:<10} | {status_texto}")
        
        print(f"{'='*80}")

    except Exception as e:
        print(f"Erro: {e}")

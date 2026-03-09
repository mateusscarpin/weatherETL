#  WeatherETL: Pipeline de Dados Climáticos (Paraná)

Este projeto implementa um pipeline de ETL para monitoramento climático de cidades do Paraná utilizando a API do OpenWeather.

##  Arquitetura do Sistema
![Arquitetura do Projeto](./arquitetura_weatherETL.png)

## Funcionamento
   Extração: Consumo de dados (JSON) via requisições HTTP.
   Transformação: Extrai e organiza informações climáticas das cidades e retorna um DataFrame com os dados processados.
   Carga: Persistência dos dados em arquivos CSV para análise.
   Análise: Verificação de limites críticos (Temperatura > 30°C ou Umidade < 30%).


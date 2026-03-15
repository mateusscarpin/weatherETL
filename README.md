#  WeatherETL: Pipeline de Dados Climáticos (Paraná)

Este projeto implementa um pipeline de ETL para monitoramento climático de cidades do Paraná utilizando a API do OpenWeather.

##  Arquitetura do Sistema
![Arquitetura do Projeto](./arquitetura_weatherETL.png)

## Funcionamento
   Extração: Dados (JSON) via requisições HTTP.
   Transformação: Extrai e organiza informações climáticas das cidades e retorna um DataFrame com os dados processados.
   Loader/carga: Persistência dos dados em arquivos CSV.
   Análise: Verificação simples de limites críticos (Temperatura > 30°C ou Umidade < 30%).

*Projeto pessoal

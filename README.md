# Análise de Performance: Anki Analytics

## Descrição do Projeto
Este projeto é uma iniciativa pessoal de análise de dados voltada para otimizar o meu aprendizado de inglês através do Anki. Utilizei Python para realizar o processo de ETL (Extração, Transformação e Carga) dos dados brutos do aplicativo, processando registros de revisão para gerar indicadores de performance visualizados no Power BI.

## Perguntas de Negócio Respondidas
* **Taxa de Retenção por Baralho**: Qual matéria está consolidada e qual exige mais revisão?
* **Horário de Melhor Desempenho**: Identificação dos picos de produtividade ao longo do dia.
* **Tempo Médio por Cartão**: Métrica de eficiência de aprendizado.
* **Relação entre Tempo de Resposta e Erro**: Identificação de gargalos de dificuldade através de um gráfico de dispersão.

## Tecnologias e Ferramentas
* **Linguagem**: Python (Pandas, SQLite3).
* **Visualização**: Power BI.
* **Fonte de Dados**: Banco de dados SQLite exportado do Anki.

## Principais Resultados (Insights)
O projeto revelou que existe uma correlação clara entre o tempo dedicado e a probabilidade de acerto. Identifiquei que baralhos com maior complexidade, como "Irregular Verbs", apresentam uma carga de revisão superior, permitindo um ajuste estratégico no meu cronograma de estudos para priorizar os temas de menor taxa de acerto.

## Modelagem de Dados
Para o cálculo da performance de aprendizado, desenvolvi medidas em DAX para garantir precisão nas análises. Abaixo, a lógica da métrica de assertividade:

![Cálculo da medida de acerto](assets/medida_acerto.png)

## Visualização dos Resultados
Abaixo, apresento os dashboards desenvolvidos no Power BI para monitoramento das métricas:

### Visão Geral
![Dashboard de Visão Geral](assets/visao_geral.png)

### Análise de Dificuldade
![Análise de Dificuldade](assets/analise_de_dificuldade.png)

## Estrutura do Projeto
* `/src`: Scripts de processamento (`processamento_dados.py`, `analisar_estudos.py`, `explorar_db.py`).
* `/data`: Base de dados e arquivos processados.
* `/dashboard`: Arquivo .pbix com o relatório completo.
* `/assets`: Prints do dashboard e medida DAX de acerto.

---

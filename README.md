# 📊 Desafio: Organizando e Analisando Dados do Airbnb (Rio de Janeiro)

## 🚀 Visão Geral do Projeto

Este projeto tem como objetivo realizar a **limpeza, transformação e análise exploratória de dados** de anúncios do **Airbnb no Rio de Janeiro**, aplicando técnicas fundamentais de **Data Cleaning & Wrangling**.

O foco é transformar dados brutos em um dataset **limpo, estruturado e pronto para modelagem**, permitindo a identificação de padrões relevantes no mercado de hospedagem por temporada.

---

## 🧠 Contexto do Desafio

Você foi contratado por uma consultoria especializada no mercado de aluguel por temporada para analisar dados de acomodações do Airbnb no Rio de Janeiro.

A partir de dois conjuntos de dados (`listings` e `reviews`), o desafio consiste em:
- Unificar as bases
- Tratar inconsistências e valores ausentes
- Identificar e remover outliers
- Transformar variáveis categóricas
- Garantir a qualidade final dos dados para análises futuras

Perguntas centrais que o projeto ajuda a responder:
- O preço é o principal fator na escolha de uma acomodação?
- Avaliações e localização influenciam mais do que o valor da diária?
- Qual o comportamento típico do mercado de hospedagem no Rio?

---

## 📁 Estrutura do Projeto

```text
desafio-cleaning-airbnb/
│
├── app/
│   ├── main.ipynb          # Notebook com todo o pipeline de análise
│   └── main.py             # Script Python com a lógica principal
│
├── data/
│   ├── listings_cleaned.csv # Dados dos anúncios
│   └── reviews.csv          # Dados das avaliações
│
├── functions/
│   └── function.py          # Funções auxiliares (estrutura preparada)
│
├── .gitignore
└── README.md

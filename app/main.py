# Desafio: Organizando e analisando dados de um Airbnb 

# @author: Guilherme Nogueira
### IMPORTAÇÕES
# Gerais
import numpy as np
import pandas as pd
from datetime import date

# Gráficos
import seaborn as sns
import matplotlib.pyplot as plt
### Etapa 01)  Carregando os dados
#### Carregando os arquivos CSV
path = "../data/"

# Carregando os dados de anúncios
df_listings = pd.read_csv(path + "listings_cleaned.csv")

# Carregando os dados de avaliações
df_reviews = pd.read_csv(path + "reviews.csv")
#### Inspeção inicial dos dados
df_listings.head()
df_reviews.head()
df_listings.shape
df_reviews.shape
df_listings.columns
df_reviews.columns
df_listings.info()
df_reviews.info()
#### Unindo os DataFrames (merge)
df = pd.merge(df_listings, df_reviews, on="id", how="inner")
df.head()
df.shape
df.info()
### Etapa 02)  Limpeza e Tratamento de Dados
#### Visão geral dos valores ausentes
df.isnull().sum()
df.info()
df.describe()
df = df.dropna()
df.info()
### Etapa 03) Tratando e Visualizando Outliers
#### Visualização inicial dos outliers (Boxplot)

#- A visualização evidencia que, embora a maioria das diárias esteja concentrada em uma faixa relativamente moderada, existem anúncios com preços extremamente elevados que podem distorcer análises estatísticas, como médias e regressões. Por isso, justifica-se o uso do método do IQR para tratamento desses valores extremos na etapa seguinte.
plt.figure(figsize=(6, 4))
plt.boxplot(df["price"])
plt.title("Boxplot do Preço das Diárias (Price)")
plt.xlabel("Preço")
plt.show()


#### Cálculo do IQR e Definição dos limites aceitáveis

#- Q1: 25% das diárias custam até aproximadamente R$ 386
#- Q3: 75% das diárias custam até aproximadamente R$ 1.036
#- IQR: o intervalo de 650 concentra a faixa “normal” de preços do mercado
df_col = df["price"]
Q1 = df_col.quantile(0.25)
Q3 = df_col.quantile(0.75)

IQR = Q3 - Q1

Q1, Q3, IQR
#- O limite inferior negativo não tem significado econômico, já que preços não podem ser negativos. Na prática, ele indica que não há outliers inferiores relevantes para a variável price
#- O limite superior de R$ 2.011,00 define o ponto a partir do qual os preços passam a ser considerados estatisticamente extremos segundo o critério do IQR.
# Definição dos limites aceitáveis

limite_superior = Q3 + 1.5 * IQR
limite_inferior = Q1 - 1.5 * IQR

print(f"Limite superior: {limite_superior}")
print(f"Limite inferior: {limite_inferior}")
outliers = df[(df["price"] >= limite_inferior) & (df["price"] <= limite_superior)]
outliers.shape
#- Isso representa a exclusão de 923 anúncios, aproximadamente 2,91% da base total.
print(f"Tamanho original: {df.shape}")
print(f"Após remoção de outliers: {outliers.shape}")
print(f"Porcentagem: {((outliers.shape[0]-df.shape[0])/outliers.shape[0])*100:.2f}%")
#Após a aplicação do método do IQR e a remoção dos valores extremos, o boxplot evidencia uma distribuição de preços mais compacta e representativa do mercado típico de hospedagem no Airbnb no Rio de Janeiro.

#- A caixa interquartil (Q1–Q3) está bem definida, indicando que a maior concentração das diárias se encontra aproximadamente entre R$ 386 e R$ 1.036, conforme identificado anteriormente.
##- A mediana permanece próxima ao centro da distribuição, sugerindo que o preço típico da diária está agora menos influenciado por valores extremos.
#- A redução significativa da dispersão em relação ao boxplot original confirma que os preços muito elevados foram adequadamente isolados.
#- Ainda se observa uma leve assimetria à direita, característica esperada em mercados imobiliários, mas agora em um nível muito mais controlado.
plt.figure(figsize=(10, 4))
plt.boxplot(outliers["price"])
plt.title("Boxplot do Preço após Remoção de Outliers (IQR)")
plt.xlabel("Preço")
plt.show()
### Etapa 04) Transformando Dados Categóricos
#- Observação: o merge já foi corretamente realizado na Etapa 01 (inner via id), então agora o foco é transformação, não integração.
df.info()
df.head()
#### Conversão explícita para o tipo categórico
df["neighbourhood_cleansed"] = df["neighbourhood_cleansed"].astype("category")
df["room_type"] = df["room_type"].astype("category")
df.info()
#### Codificação das categorias em valores numéricos
# Tipo de acomodação
df["room_type_code"] = df["room_type"].cat.codes

# Bairro
df["neighbourhood_code"] = df["neighbourhood_cleansed"].cat.codes
df[[
    "neighbourhood_cleansed", "neighbourhood_code",
    "room_type", "room_type_code"
]].head()
print(df["room_type"].value_counts())
print("\n")
print(df["room_type_code"].value_counts())
print(df["neighbourhood_cleansed"].value_counts())
print("\n")
print(df["neighbourhood_code"].value_counts())
### Etapa 05)  Conferindo Resultado Final
#### Verificação estrutural do dataset
df.head()
#### Estrutura e tipos de dados
df.info()

#### Conferência estatística final
df.describe()
#### Verificação das colunas disponíveis
df.columns
#### Remoção de colunas redundantes
df_model = df.drop(columns=[
    "room_type",
    "neighbourhood_cleansed"
])
df_model.head()

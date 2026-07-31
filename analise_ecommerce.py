import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import data_generator

df_vendas = data_generator.gerador_dados(500)
df_vendas['Data_Pedido'] = pd.to_datetime(df_vendas['Data_Pedido'])
df_vendas['Faturamento'] = df_vendas['Preco_Unitario'] * df_vendas['Quantidade']
df_vendas['Status_Entrega'] = df_vendas['Estado'].apply(lambda estado: 'Rápida' if estado in ['SP', 'RJ', 'MG'] else 'Normal')

top_10_produtos = df_vendas.groupby('Nome_Produto')['Quantidade'].sum().sort_values(ascending = False).head(10)
print(top_10_produtos)

#Top 10 Produtos mais vendidos.
sns.set_style('whitegrid')
plt.figure(figsize=(12,7))
top_10_produtos.sort_values(ascending=True).plot(kind = 'barh', color = 'skyblue')
plt.title('Top 10 Produtos Mais Vendidos', fontsize = 16)
plt.xlabel('Quantidade Vendida', fontsize = 12)
plt.ylabel('Produto', fontsize = 12)
plt.tight_layout()

#Faturamento Mensal
df_vendas['Mes'] = df_vendas['Data_Pedido'].dt.to_period('M')
faturamento_mensal = df_vendas.groupby('Mes')['Faturamento'].sum()
faturamento_mensal.index = faturamento_mensal.index.strftime('%Y-%m')
plt.figure(figsize = (12,6))
faturamento_mensal.plot(kind = 'line', marker = 'o', linestyle = '-', color = 'lightblue')
plt.title('Evolução do Faturamento Mensal', fontsize = 16)
plt.xlabel('Mês', fontsize = 12)
plt.ylabel('Faturamento R($)', fontsize = 12)
plt.xticks(rotation = 45)
plt.grid(True, which='both', linestyle = '--', linewidth = 0.5)
plt.tight_layout()

#Vendas por Estado
vendas_estado = df_vendas.groupby('Estado')['Faturamento'].sum().sort_values(ascending= False)
vendas_estado.map('R$ {:,.2f}'.format)
plt.figure(figsize= (12,7))
vendas_estado.plot(kind='bar',color=sns.dark_palette('xkcd:golden',7))
plt.title('Faturamento por Estado', fontsize = 16)
plt.xlabel('Estado', fontsize = 12)
plt.ylabel('Faturamento R($)', fontsize = 12)
plt.tight_layout()

#Faturamento total por categoria
faturamento_categoria = df_vendas.groupby('Categoria')['Faturamento'].sum().sort_values(ascending = False)
faturamento_categoria.map('R$ {:,.2f}'.format)
plt.figure(figsize = (12,6))
faturamento_categoria.plot(kind = 'bar', color = sns.dark_palette('xkcd:golden',7))
plt.title('Faturamento por Categoria', fontsize = 16)
plt.xlabel('Categoria', fontsize = 12)
plt.ylabel('Faturamento', fontsize = 12)
plt.tight_layout()
plt.show()

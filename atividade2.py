# Quais produtos obtiveram as menores vendas e até que ponto eles se concentram; 
# Valor que representa o padrão central das vendas; 
# A partir de que faixa estão os produtos com maior representatividade financeira. 
# Essas informações auxiliam na comparação do desempenho financeiro dos produtos e apoiam decisões relacionadas ao planejamento comercial. 
# Os dados estão na planilha_moveis.csv

import pandas as pd
import numpy as np

df_moveis = pd.read_csv('planilha_moveis.csv')
#print (df_moveis)

df_moveis ['Total Arrecadado (R$)'] = (
    df_moveis ['Vendidos'] * 
    df_moveis ['Preco']
)

print (df_moveis [['Produto', 'Total Arrecadado (R$)']])

**************************** Padrao Central ****************************
# mediana = np.median (df_moveis['Total Arrecadado (R$)'])
# print (f'Mediana: {mediana:.2f}')
# media = np.mean (df_moveis['Total Arrecadado (R$)'])
# print (f'Média: {media:.2f}')

**************************** Array ****************************
array_totalarrecadado = np.array(df_moveis['Total Arrecadado (R$)'])
# print (array_totalarrecadado)

******************** 10% Menores Vendas ****************************
q1 = np.quantile (array_totalarrecadado, 0.10)
q2 = np.quantile (array_totalarrecadado, 0.50)
q3 = np.quantile (array_totalarrecadado, 0.90)

print (f'\nValor Limite dos 10% menores arrecadações por ítem: {q1:.2f}')
print ('\n Produtos com menor venda: ')
print (df_moveis[df_moveis['Total Arrecadado (R$)'] < q1])


**************************** 10% Maiores Vendas ****************************
print (f'\nValor Limite dos 10% maiores arrecadações por ítem: {q3:.2f}')
print ('\n Produtos com maior venda: ')
print (df_moveis[df_moveis['Total Arrecadado (R$)'] > q3])

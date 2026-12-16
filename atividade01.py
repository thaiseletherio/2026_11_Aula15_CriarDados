#python -m venv venv
#source ./venv/Scripts/activate
# pip install pandas
#pip install sqlalchemy pymysql

import pandas as pd
from sqlalchemy import create_engine

host = 'localhost'
user = 'root'
password = ''
database = 'bd_aula15_out2026'
engine = create_engine (
    f'mysql+pymysql://{user}:{password}@{host}/{database}'
)

############################ Base Total ##################################
querybasetotal = "SELECT * FROM materiais_construcao"
df_materiais = pd.read_sql (querybasetotal, engine)
print (df_materiais)

############################ Produto e Preço ##################################
queryprecoproduto = "SELECT produto, preco FROM materiais_construcao"
df_pp = pd.read_sql (queryprecoproduto, engine)
print (df_pp)

# ############################ Cimento ##################################
querycimento = "SELECT * FROM materiais_construcao WHERE categoria = 'cimento'"
df_cimento = pd.read_sql (querycimento, engine)
print (df_cimento)

# ############################ Preço Acima de 200 ##################################
querypreco = "SELECT * FROM materiais_construcao WHERE preco > 200"
df_preço = pd.read_sql (querypreco, engine)
print(df_preço)


# ############################ Preço Acima de 200 ##################################
queryquantcimento = "SELECT * FROM materiais_construcao WHERE quantidade_vendida > 3000 AND categoria = 'cimento'"
df_qc = pd.read_sql (queryquantcimento, engine)
print (df_qc)

# ############################ Votoran ##################################
queryvotoran = "SELECT * FROM materiais_construcao WHERE fornecedor = 'votoran'"
df_votoran = pd.read_sql (queryvotoran, engine)
print (df_votoran)

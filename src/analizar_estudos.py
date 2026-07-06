import sqlite3
import pandas as pd
import os

# Define o caminho para a pasta 'collection' na mesma pasta do script
caminho_script = os.path.dirname(os.path.abspath(__file__))
caminho_db = os.path.join(caminho_script, 'collection', 'collection.anki2')

print(f"DEBUG: Tentando abrir o banco de dados em: {caminho_db}")
print(f"O arquivo existe? {os.path.exists(caminho_db)}")

try:
    conexao = sqlite3.connect(caminho_db)
    query = "SELECT * FROM revlog ORDER BY id DESC LIMIT 5;"
    df = pd.read_sql_query(query, conexao)
    
    print("Últimas 5 revisões registradas:")
    print(df[['id', 'cid', 'ease', 'time']])
    
    conexao.close()
except sqlite3.Error as e:
    print(f"Erro ao conectar ao banco de dados: {e}")

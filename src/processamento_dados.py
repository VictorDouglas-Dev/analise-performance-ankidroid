import sqlite3
import pandas as pd
import os

pasta_do_script = os.path.dirname(os.path.abspath(__file__))
caminho_db = os.path.join(os.path.dirname(pasta_do_script), 'data', 'collection.anki2')

def processar_dados():
    if not os.path.exists(caminho_db):
        print("Erro: Banco de dados não encontrado.")
        return None

    conn = sqlite3.connect(caminho_db)
    
    # Query SQL para trazer a revisão, o card e o nome do baralho
    query = """
    SELECT 
        r.*, 
        d.name as nome_baralho
    FROM revlog r
    JOIN cards c ON r.cid = c.id
    JOIN decks d ON c.did = d.id
    """
    
    df = pd.read_sql(query, conn)
    conn.close()

    # Processamento de datas
    df['data_revisao'] = pd.to_datetime(df['id'], unit='ms')
    
    # Exportação para CSV
    caminho_csv = os.path.join(os.path.dirname(pasta_do_script), 'data', 'estudos_tratados.csv')
    df.to_csv(caminho_csv, index=False)
    print("Sucesso! Dados exportados com a coluna nome_baralho.")
    
    return df

if __name__ == "__main__":
    processar_dados()

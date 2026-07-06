import sqlite3
import pandas as pd
import os
import zipfile # Import necessário!

def verificar_dados():
    pasta_data = 'data'
    # Lista arquivos .anki2 na pasta data
    arquivos = [f for f in os.listdir(pasta_data) if f.endswith('.anki2')]
    
    print(f"{'Arquivo':<30} | {'Registros em revlog'}")
    print("-" * 50)

    for arquivo in arquivos:
        caminho_completo = os.path.join(pasta_data, arquivo)
        try:
            conn = sqlite3.connect(caminho_completo)
            query = "SELECT COUNT(*) as total FROM revlog"
            contagem = pd.read_sql_query(query, conn)
            print(f"{arquivo:<30} | {contagem['total'][0]}")
            conn.close()
        except Exception as e:
            print(f"{arquivo:<30} | Erro: {e}")

def listar_zip():
    caminho_zip = 'collection.zip'
    if os.path.exists(caminho_zip):
        print("\nArquivos encontrados dentro do ZIP:")
        with zipfile.ZipFile(caminho_zip, 'r') as zip_ref:
            for arquivo in zip_ref.namelist():
                print(f"- {arquivo}")
    else:
        print("\nArquivo 'collection.zip' não encontrado na raiz.")

if __name__ == "__main__":
    verificar_dados()
    listar_zip()

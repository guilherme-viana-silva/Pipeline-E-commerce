import pandas as pd
from sqlalchemy import create_engine, text
from utils.create_db import DATABASE_URL, nome_database
import logging

engine = create_engine(DATABASE_URL.set(database=nome_database))

def consultar_sql(query, conexão = engine) -> pd.DataFrame | None:
    try:
        with conexão.connect() as conn:
            return pd.read_sql(text(query), conn)
    except Exception as e:
        logging.exception(f"Erro ao executar a consulta SQL: {e}")
        return None

if __name__ == "__main__":
    query = "SELECT * FROM produtos;" 
    print(consultar_sql(query))
    engine.dispose()

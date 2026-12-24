import pandas as pd
from models.endereco import Endereço
from sqlalchemy import create_engine, Integer, VARCHAR
from utils.create_db import DATABASE_URL, nome_database
import logging
from datetime import datetime

logging.basicConfig(level=logging.INFO,format='INFO:%(message)s')

engine = create_engine(DATABASE_URL.set(database=nome_database))

def load_endereço(df_endereços, nome_tabela, conexão=engine, modo="append", *, propagar_erro=False) -> None:

    try:
        df_endereços.to_sql(name=nome_tabela,con=conexão,if_exists=modo,index=False,dtype={"id_cliente": Integer, "cep": VARCHAR(15),
                                                                                           "estado": VARCHAR(30), "cidade": VARCHAR(30), "numero_casa": Integer})
        logging.info(f"  Conexão validada e dados carregados com sucesso... Executado em: {datetime.now()}")

    except Exception as e:
        if propagar_erro:
            raise
        logging.exception(f"  Erro: {e}")

if __name__ == "__main__":
    load_endereço()
    engine.dispose()

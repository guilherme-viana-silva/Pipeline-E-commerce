from datetime import date
from models.pedido import Pedido,datetime
import pandas as pd
from sqlalchemy import create_engine, Integer,VARCHAR,DATE
from utils.create_db import DATABASE_URL, nome_database
import logging

logging.basicConfig(level=logging.INFO,format='INFO:%(message)s')

engine = create_engine(DATABASE_URL.set(database=nome_database))

def load_pedido(df_pedidos, nome_tabela, conexão=engine, modo="append", *, propagar_erro=False) -> None:
    try:
        df_pedidos.to_sql(name=nome_tabela, con=conexão, if_exists=modo, index=False, dtype={"id_cliente": Integer, "id_produto": Integer,
                                                                                          "data_envio": DATE, "status": VARCHAR(15)})
        logging.info(f"  Conexão validada e dados carregados com sucesso... Executado em: {datetime.now()}")

    except Exception as e:
        if propagar_erro:
            raise
        logging.exception(f"  Erro: {e}")

if __name__ == "__main__":
    load_pedido()
    engine.dispose()

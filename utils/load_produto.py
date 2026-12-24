from models.produto import Produto
import pandas as pd
from sqlalchemy import create_engine, Integer,VARCHAR,DECIMAL
from utils.create_db import DATABASE_URL, nome_database
import logging
from datetime import datetime

logging.basicConfig(level=logging.INFO,format='INFO:%(message)s')

engine = create_engine(DATABASE_URL.set(database=nome_database))

def load_produto(df_produtos, nome_tabela, conexão=engine, modo="append", *, propagar_erro=False) -> None:

    try:
        df_produtos.to_sql(name=nome_tabela, con=conexão, if_exists=modo, index=False, dtype={"preço": DECIMAL(10,2), "nome_produto": VARCHAR(40),
                                                                                           "categoria": VARCHAR(30), "estoque": Integer})
        logging.info(f"  Conexão validada e dados carregados com sucesso... Executado em: {datetime.now()}")
    
    except Exception as e:
        if propagar_erro:
            raise
        logging.exception(f"  Erro: {e}")

if __name__ == "__main__":
    load_produto()
    engine.dispose()

import pandas as pd
from models.cliente import Cliente
from sqlalchemy import create_engine, VARCHAR
from utils.create_db import DATABASE_URL, nome_database
import logging
from datetime import datetime

logging.basicConfig(level=logging.INFO,format='INFO:%(message)s')

engine = create_engine(DATABASE_URL.set(database=nome_database))

def load_cliente(df_clientes, nome_tabela, conexão=engine, modo="append", *, propagar_erro=False) -> None:

    try:
        df_clientes.to_sql(name=nome_tabela,con=conexão,if_exists=modo,index=False,dtype={"nome": VARCHAR(30), "sobrenome": VARCHAR(30), "cpf": VARCHAR(20),
                                                                                   "email": VARCHAR(40), "telefone": VARCHAR(30)})
        logging.info(f"  Conexão validada e dados carregados com sucesso... Executado em: {datetime.now()}")

    except Exception as e:
        if propagar_erro:
            raise
        logging.exception(f"  Erro: {e}")

if __name__ == "__main__":
    load_cliente()
    engine.dispose()

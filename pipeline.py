from pathlib import Path
import pandas as pd
from psycopg2.errors import DuplicateDatabase
from sqlalchemy import create_engine, inspect, text
from sqlalchemy.exc import ProgrammingError
from utils.create_db import DATABASE_URL, create_tables, nome_database
from utils.create_db import engine as engine_postgres
from utils.load_cliente import load_cliente
from utils.load_endereco import load_endereço
from utils.load_pedido import load_pedido
from utils.load_produto import load_produto
import logging
from logging import basicConfig, INFO, info

basicConfig(level=INFO)

def pipeline():
    if not nome_database:
        raise ValueError("Defina nome_database no arquivo .env.")

    pasta_csv = Path(__file__).resolve().parent / "arquivos_csv"
    df_produtos = pd.read_csv(pasta_csv / "produtos.csv")
    df_clientes = pd.read_csv(pasta_csv / "clientes.csv", dtype=str)
    df_enderecos = pd.read_csv(pasta_csv / "endereços.csv", dtype={"cep": str})
    df_pedidos = pd.read_csv(pasta_csv / "pedidos.csv")
    df_pedidos["data_envio"] = pd.to_datetime(df_pedidos["data_envio"]).dt.date

    with engine_postgres.connect() as conexao:
        banco_existe = conexao.scalar(
            text("SELECT 1 FROM pg_database WHERE datname = :nome"),
            {"nome": nome_database},
        )
        if not banco_existe:
            identificador = conexao.dialect.identifier_preparer.quote_identifier(nome_database)
            try:
                conexao.exec_driver_sql(f"CREATE DATABASE {identificador}")
                info("Banco de dados %s criado com sucesso.", nome_database)
            except ProgrammingError as erro:
                if not isinstance(erro.orig, DuplicateDatabase):
                    raise

    engine = create_engine(DATABASE_URL.set(database=nome_database))
    try:
        with engine.begin() as conexao:
            inspector = inspect(conexao)
            tabelas = ("produtos", "clientes", "endereços", "pedidos")
            tabelas_novas = {tabela for tabela in tabelas if not inspector.has_table(tabela)}
            if tabelas_novas:
                create_tables()
            if "endereços" in tabelas_novas:
                conexao.execute(text("""
                    ALTER TABLE endereços DROP CONSTRAINT IF EXISTS endereços_id_cliente_fkey
                """))
            if "pedidos" in tabelas_novas:
                conexao.execute(text("""
                    ALTER TABLE pedidos
                        DROP CONSTRAINT IF EXISTS pedidos_id_cliente_fkey,
                        DROP CONSTRAINT IF EXISTS pedidos_id_produto_fkey
                """))

        with engine.begin() as conexao:
            conexao.execute(text("LOCK TABLE clientes, produtos IN SHARE ROW EXCLUSIVE MODE"))
            if conexao.scalar(text(
                "SELECT EXISTS (SELECT 1 FROM clientes) OR EXISTS (SELECT 1 FROM produtos)"
            )):
                raise ValueError("Use um banco com as tabelas de clientes e produtos vazias.")

            load_produto(df_produtos, "produtos", conexao, propagar_erro=True)
            load_cliente(df_clientes, "clientes", conexao, propagar_erro=True)

            ids_clientes = conexao.scalars(text("SELECT id_cliente FROM clientes ORDER BY id_cliente"))
            ids_produtos = conexao.scalars(text("SELECT id_produto FROM produtos ORDER BY id_produto"))
            clientes = dict(enumerate(ids_clientes, start=1))
            produtos = dict(enumerate(ids_produtos, start=1))
            df_enderecos["id_cliente"] = df_enderecos["id_cliente"].map(clientes)
            df_pedidos["id_cliente"] = df_pedidos["id_cliente"].map(clientes)
            df_pedidos["id_produto"] = df_pedidos["id_produto"].map(produtos)

            load_endereço(df_enderecos, "endereços", conexao, propagar_erro=True)
            load_pedido(df_pedidos, "pedidos", conexao, propagar_erro=True)
    finally:
        engine.dispose()

    logging.info("  Os quatro CSVs foram carregados no PostgreSQL.")

if __name__ == "__main__":
    pipeline()

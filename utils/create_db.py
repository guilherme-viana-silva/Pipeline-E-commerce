from sqlalchemy import create_engine, text, URL
from dotenv import load_dotenv
import os

load_dotenv()

senha = os.getenv("senha_postgres") # Carrega a senha do banco de dados do arquivo .env
nome_database = os.getenv("nome_database") # Carrega o nome do banco de dados do arquivo .env

DATABASE_URL = URL.create("postgresql+psycopg2", username="postgres", password=senha,
                          host=os.getenv("POSTGRES_HOST", "localhost"),
                          port=5432, database="postgres")

engine = create_engine(DATABASE_URL, isolation_level="AUTOCOMMIT")

def create_tables():
    engine_database = create_engine(DATABASE_URL.set(database=nome_database))
    try:
        with engine_database.begin() as conn:
            conn.execute(text("""
                CREATE TABLE IF NOT EXISTS clientes (
                    id_cliente INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                    nome VARCHAR(30),
                    sobrenome VARCHAR(30),
                    cpf VARCHAR(20),
                    email VARCHAR(40),
                    telefone VARCHAR(30)
                )
            """))
            conn.execute(text("""
                CREATE TABLE IF NOT EXISTS produtos (
                    id_produto INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                    nome_produto VARCHAR(40),
                    preço DECIMAL(10, 2),
                    categoria VARCHAR(30),
                    estoque INTEGER
                )
            """))

            conn.execute(text("""
                CREATE TABLE IF NOT EXISTS endereços (
                    id_endereço INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                    id_cliente INTEGER NOT NULL REFERENCES clientes(id_cliente),
                    cep VARCHAR(15),
                    estado VARCHAR(30),
                    cidade VARCHAR(30),
                    numero_casa INTEGER
                )
            """))
            conn.execute(text("""
                CREATE TABLE IF NOT EXISTS pedidos (
                    id_pedido INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                    id_cliente INTEGER NOT NULL REFERENCES clientes(id_cliente),
                    id_produto INTEGER NOT NULL REFERENCES produtos(id_produto),
                    data_envio DATE,
                    status VARCHAR(15)
                )
            """))

        print("Criação das tabelas concluída com sucesso.")
    finally:
        engine_database.dispose()

def create_database():
    try:
        if not nome_database:
            raise ValueError("Defina nome_database no arquivo .env.")
        with engine.connect() as conn:
            existe = conn.execute(text("SELECT 1 FROM pg_database WHERE datname = :nome"),
                                  {"nome": nome_database}).scalar()
            if existe:
                print(f"Banco de dados '{nome_database}' já existe.")
            else:
                identificador = conn.dialect.identifier_preparer.quote_identifier(nome_database)
                conn.exec_driver_sql(f"CREATE DATABASE {identificador}")
                print(f"Banco de dados '{nome_database}' criado com sucesso.")
        create_tables()
    except Exception as e:
        print(f"Erro ao criar o banco de dados: {e}")

if __name__ == "__main__":
    create_database()
    engine.dispose()

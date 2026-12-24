# Pipeline E-commerce

O objetivo deste projeto foi praticar engenharia de dados e programação orientada a objetos em Python por meio de um pipeline ETL (extração, transformação e carga) de dados de e-commerce.

- **Extração com pandas.** O pipeline lê quatro arquivos CSV de clientes, produtos, endereços e pedidos em DataFrames.
- **Transformação com pandas.** A data de envio é convertida para o tipo data. Campos como CPF e CEP são lidos como texto para preservar zeros à esquerda. Os endereços e pedidos são associados aos IDs gerados para clientes e produtos no PostgreSQL.
- **Carga e consultas com SQLAlchemy e PostgreSQL.** O pipeline cria o banco e as tabelas quando necessário e grava os quatro conjuntos de dados em uma única transação. As consultas em SQL usam `JOIN` para relacionar clientes aos seus endereços, pedidos e produtos.
- **Ambiente com Docker Compose.** A aplicação Python e o PostgreSQL rodam em contêineres. O pipeline aguarda o banco ficar pronto, e os dados ficam em um volume persistente.

No menu de cadastro, classes Python representam clientes, produtos, endereços e pedidos. O menu também permite consultar os registros com SQL.

## Executar com Docker

Com o Docker Desktop aberto, entre na pasta do projeto no PowerShell. Na primeira execução, crie o `.env` a partir do modelo:

```powershell
Copy-Item .env.example .env
```

Preencha `senha_postgres` no `.env` com uma senha para o banco local. Os quatro CSVs incluídos na pasta `arquivos_csv/` já podem ser usados para testar a importação:

```powershell
docker compose run --build --rm app
```

O Compose inicia o PostgreSQL e executa a importação quando o banco estiver pronto. O pipeline cria o banco indicado por `nome_database` se ele ainda não existir. A importação exige que as tabelas de clientes e produtos estejam vazias.

Após a importação, abra o menu interativo:

```powershell
docker compose run --rm app python menu.py
```

Para parar o banco e preservar os dados do volume:

```powershell
docker compose down
```

## Formato dos CSVs

Para usar seus próprios arquivos, coloque-os em `arquivos_csv/` com os seguintes nomes e cabeçalhos:

| Arquivo | Colunas |
| --- | --- |
| `clientes.csv` | `nome`, `sobrenome`, `cpf`, `email`, `telefone` |
| `produtos.csv` | `nome_produto`, `preço`, `categoria`, `estoque` |
| `endereços.csv` | `id_cliente`, `cep`, `estado`, `cidade`, `numero_casa` |
| `pedidos.csv` | `id_cliente`, `id_produto`, `data_envio`, `status` |

Salve os arquivos em UTF-8, com vírgula como separador. Use a posição do cliente em `clientes.csv` como `id_cliente` e a posição do produto em `produtos.csv` como `id_produto`, contando a primeira linha de dados como 1. Use `YYYY-MM-DD` para `data_envio`.

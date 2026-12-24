import logging
import pandas as pd
from utils.load_cliente import load_cliente, Cliente
from utils.load_endereco import load_endereço, Endereço
from utils.load_produto import load_produto, Produto
from utils.load_pedido import load_pedido, Pedido
from logging import basicConfig, INFO
from time import sleep
from utils.consultar_sql import consultar_sql
from utils.create_db import create_database

basicConfig(level=INFO)

if __name__ == "__main__":
    print("Bem-vindo ao sistema de cadastro e consulta de dados do E-commerce!\n")
    print("Crie o banco de dados antes de cadastrar os dados (Opcão 0).\n")
    print("Cadastre os produtos e os clientes antes dos endereços e dos pedidos.\n")
    print("Por favor, insira as informações abaixo:\n")
    print("==============================================\n")

print("============={MENU DO E-COMMERCE}=============\n")
print("0 - Criar banco de dados\n")
print("1 - Cadastrar Produto\n")
print("2 - Cadastrar Cliente\n")
print("3 - Cadastrar Endereço\n")
print("4 - Cadastrar Pedido\n")
print("5 - Consultar Dados no sistema (SQL)\n")
print("6 - Sair do sistema\n")

opcao = int(input("Digite a opção desejada: "))

if opcao == 0:
    create_database()

elif opcao == 1:
    produto_nome = input("Digite o nome do produto: ").title()
    produto_preco = float(input("Digite o preço do produto: "))
    produto_categoria = input("Digite a categoria do produto: ").title()
    produto_estoque = int(input("Digite o estoque do produto: "))

    cadastro_produto = Produto(produto_nome, produto_preco, produto_categoria, produto_estoque)
    print(f"Produto cadastrado com sucesso! \nNome: {cadastro_produto.nome} \nPreço: {cadastro_produto.preco} \nCategoria: {cadastro_produto.categoria} \nEstoque: {cadastro_produto.estoque}")

    sleep(2)  # Pausa de 2 segundos antes de salvar no DataFrame

    df_produto = pd.DataFrame([{
        "nome_produto": cadastro_produto.nome,
        "preço": cadastro_produto.preco,
        "categoria": cadastro_produto.categoria,
        "estoque": cadastro_produto.estoque
    }])

    load_produto(df_produtos=df_produto, nome_tabela="produtos", modo="append")

elif opcao == 2:
    cliente_nome = input("Digite o nome do cliente: ").title()
    cliente_sobrenome = input("Digite o sobrenome do cliente: ").title()
    cliente_cpf = input("Digite o CPF do cliente: ")
    cliente_email = input("Digite o email do cliente: ")
    cliente_telefone = input("Digite o telefone do cliente: ")

    cadastro_cliente = Cliente(cliente_nome, cliente_sobrenome, cliente_cpf, cliente_email, cliente_telefone)
    print(f"Cliente cadastrado com sucesso! \nNome: {cadastro_cliente.nome} \nSobrenome: {cadastro_cliente.sobrenome} \nCPF: {cadastro_cliente.cpf} \nEmail: {cadastro_cliente.email} \nTelefone: {cadastro_cliente.telefone}")

    sleep(2)  # Pausa de 2 segundos antes de salvar no DataFrame

    df_cliente = pd.DataFrame([{
        "nome": cadastro_cliente.nome,
        "sobrenome": cadastro_cliente.sobrenome,
        "cpf": cadastro_cliente.cpf,
        "email": cadastro_cliente.email,
        "telefone": cadastro_cliente.telefone
    }])

    load_cliente(df_clientes=df_cliente, nome_tabela="clientes", modo="append")

elif opcao == 3:
    endereco_id_cliente = int(input("Digite o ID do cliente para o endereço: "))
    endereco_cep = input("Digite o CEP do endereço: ")
    endereco_estado = input("Digite o estado do endereço: ").title()
    endereco_cidade = input("Digite a cidade do endereço: ").title()
    endereco_numero = int(input("Digite o número da casa do endereço: "))

    cadastro_endereco = Endereço(endereco_id_cliente, endereco_cep, endereco_estado, endereco_cidade, endereco_numero)
    print(f"Endereço cadastrado com sucesso! \nID Cliente: {cadastro_endereco.id_cliente} \nCEP: {cadastro_endereco.cep} \nEstado: {cadastro_endereco.estado} \nCidade: {cadastro_endereco.cidade} \nNúmero da Casa: {cadastro_endereco.numero}")

    sleep(2)  # Pausa de 2 segundos antes de salvar no DataFrame

    df_endereco = pd.DataFrame([{
        "id_cliente": cadastro_endereco.id_cliente,
        "cep": cadastro_endereco.cep,
        "estado": cadastro_endereco.estado,
        "cidade": cadastro_endereco.cidade,
        "numero_casa": cadastro_endereco.numero
    }])

    load_endereço(df_endereços=df_endereco, nome_tabela="endereços", modo="append")

elif opcao == 4:
    pedido_id_cliente = int(input("Digite o ID do cliente para o pedido: "))
    pedido_id_produto = int(input("Digite o ID do produto para o pedido: "))
    pedido_data_envio = input("Digite a data de envio do pedido (YYYY-MM-DD): ")
    pedido_status = input("Digite o status do pedido: ").title()

    cadastro_pedido = Pedido(pedido_id_cliente, pedido_id_produto, pedido_data_envio, pedido_status)
    print(f"Pedido cadastrado com sucesso! \nID Cliente: {cadastro_pedido.id_cliente} \nID Produto: {cadastro_pedido.id_produto} \nData de Envio: {cadastro_pedido.data_envio} \nStatus: {cadastro_pedido.status}")

    sleep(2)  # Pausa de 2 segundos antes de salvar no DataFrame

    df_pedido = pd.DataFrame([{
        "id_cliente": cadastro_pedido.id_cliente,
        "id_produto": cadastro_pedido.id_produto,
        "data_envio": cadastro_pedido.data_envio,
        "status": cadastro_pedido.status
    }])

    load_pedido(df_pedidos=df_pedido, nome_tabela="pedidos", modo="append")

elif opcao == 5:
    print("Consultando dados no sistema...\n")
    consulta_sql = input("Digite a consulta SQL desejada: ")
    resultado_consulta = consultar_sql(consulta_sql)
    print("Resultado da consulta:\n", resultado_consulta)

elif opcao == 6:
    logging.info("  Saindo do sistema de cadastro.")
    
else:
    logging.info("  Opção inválida. Por favor, selecione uma opção válida do menu.")

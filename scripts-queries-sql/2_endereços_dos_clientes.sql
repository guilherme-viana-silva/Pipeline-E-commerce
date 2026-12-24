-- Active: 1773698948922@@127.0.0.1@5432@ecommerce
-- Exemplo de consulta SQL para obter os endereços dos clientes
select
       t1.id_cliente,
       concat(t1.nome, ' ', t1.sobrenome) as nome_completo,
       t2.cep,
       t2.estado,
       t2.cidade,
       t2.numero_casa

from clientes as t1
join endereços as t2 on t1.id_cliente = t2.id_cliente
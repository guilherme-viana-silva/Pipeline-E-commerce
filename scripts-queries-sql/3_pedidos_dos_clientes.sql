-- Exemplo de consulta SQL para obter os pedidos dos clientes
select
	t1.id_cliente,
	concat(t1.nome, ' ', t1.sobrenome) as nome_completo,
	t3.nome_produto,
	t2.data_envio,
	t2.status

from clientes as t1
join pedidos as t2 on t1.id_cliente = t2.id_cliente
join produtos as t3 on t2.id_produto = t3.id_produto

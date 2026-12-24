from datetime import date,datetime

class Pedido:
    
    def __init__(self: object, id_cliente: int, id_produto: int, data_envio: date, status: str) -> None:
        self.__id_cliente: int = id_cliente
        self.__id_produto: int = id_produto
        self.__data_envio: date = data_envio
        self.__status: str = status

    @property
    def id_cliente (self: object) -> int:
        return self.__id_cliente

    @property
    def id_produto (self: object) -> int:
        return self.__id_produto

    @property
    def data_envio (self: object) -> date:
        return self.__data_envio

    @property
    def status (self: object) -> str:
        return self.__status

    def __str__(self: object) -> str:
        return f" id_cliente: {self.id_cliente}\n id_produto: {self.id_produto}\n data_de_envio: {self.data_envio}\n status: {self.status}"

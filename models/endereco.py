class Endereço:

    def __init__(self: object, id_cliente: int, cep: str, estado: str, cidade: str, numero: int) -> None:
        self.__id_cliente: int = id_cliente
        self.__cep: str = cep
        self.__estado: str = estado
        self.__cidade: str = cidade
        self.__numero: int = numero
    
    @property
    def id_cliente (self: object) -> int:
        return self.__id_cliente

    @property
    def cep (self: object) -> str:
        return self.__cep

    @property
    def estado (self: object) -> str:
        return self.__estado

    @property
    def cidade (self: object) -> str:
        return self.__cidade

    @property
    def numero (self: object) -> str:
        return self.__numero

    def __str__(self: object) -> str:
        return f" id_cliente: {self.id_cliente}\n cep: {self.__cep}\n estado: {self.__estado}\n cidade: {self.__cidade}\n numero_casa: {self.__numero}"

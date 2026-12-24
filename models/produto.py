class Produto:
    
    def __init__(self: object,nome: str, preco: float, categoria: str, estoque: int) -> None:
        self.__nome: str = nome
        self.__preco: float = preco
        self.__categoria: str = categoria
        self.__estoque: int = estoque

    @property
    def nome (self: object) -> str:
        return self.__nome

    @property
    def preco (self: object) -> float:
        return self.__preco

    @property
    def categoria (self: object) -> str:
        return self.__categoria

    @property
    def estoque (self: object) -> int:
        return self.__estoque

    def __str__(self: object) -> str:
        return f" nome: {self.nome}\n preço: {self.preco}\n categoria: {self.categoria}\n estoque: {self.estoque}"

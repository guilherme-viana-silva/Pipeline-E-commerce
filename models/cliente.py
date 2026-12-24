class Cliente:

    def __init__(self: object, nome: str, sobrenome: str, cpf: str, email: str, telefone: str) -> None:
        self.__nome: str = nome
        self.__sobrenome: str = sobrenome
        self.__cpf: str = cpf
        self.__email: str = email
        self.__telefone: str = telefone

    @property
    def nome(self) -> str:
        return self.__nome

    @property
    def sobrenome(self) -> str:
        return self.__sobrenome

    @property
    def cpf (self: object) -> str:
        return self.__cpf

    @property
    def email (self: object) -> str:
        return self.__email

    @property
    def telefone (self: object) -> str:
        return self.__telefone

    def __str__(self: object) -> str:
        return f" nome: {self.nome}\n sobrenome: {self.sobrenome}\n cpf: {self.cpf}\n email: {self.email}\n telefone: {self.telefone}"

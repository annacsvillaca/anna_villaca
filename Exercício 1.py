class Pessoa:
    def __init__(self,nome,idade,cpf):
        self.nome = nome
        self._idade = idade
        self.__cpf = cpf

    def get_home(self):
        return self.nome

    def set_nome(self,novo_nome):
        self.nome = novo_nome

    def alterar_idade(self,nova_idade):
        self._idade) = nova_idade

pessoa_1 = Pessoa("Caio,12,123456789")
print(pessoa_1.nome)
print(pessoa_1.get_nome())
from abc import ABC

class Robo(ABC):
    def executar_tarefa(self):
        print("OIOIOI")
    def desligar(self):
        pass
class Modelo(Robo):
    def __init__(self,nome,altura,roupa):
        self.nome = nome+" BATATA!!"
        self.altura = altura
        self.roupa = roupa
    def executar_tarefa(self):
        print("Desfilando")
    def desligar(self):
        print("Parava de forma DIVONICA")

modelo_1 = Modelo("Divo",1.85,"Roupa Babilônica")
print(modelo_1.roupa)
modelo_1.executar_tarefa()
modelo_1.desligar()

from humano import Humano

class Professor(Humano):
    def __init__(self,nome,matricula):
        super().__init__(nome)
        self.matricula = matricula
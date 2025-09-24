from humano import Humano

class Aluno(Humano):
    def __int__(self,nome,rm):
        super(Aluno, self).__int__(nome)
        self.rm = rm + ".143"
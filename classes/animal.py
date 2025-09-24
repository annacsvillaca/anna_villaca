class Animal:
    def __init__(self, nome):
        self.nome = nome

    def comunicar(self):
        return "O animal emite um som."

# Herança simples
class Cachorro(Animal):
    def __init__(self, nome, raca):
        super().__init__(nome)
        self.raca = raca

    def comunicar(self):
        return f"{self.nome} (um {self.raca}) late: Au au!"

class Gato(Animal):
    def __init__(self, nome, cor):
        super().__init__(nome)
        self.cor = cor

    def comunicar(self):
        return f"{self.nome} (um gato {self.cor}) mia: Miau!"

# Herança múltipla
class Mamifero:
    def __init__(self, tem_pelo=True):
        self.tem_pelo = tem_pelo

    def descricao_mamifero(self):
        return "É um mamífero com pelo." if self.tem_pelo else "É um mamífero sem pelo."

class Elefante(Animal, Mamifero):
    def __init__(self, nome, peso):
        Animal.__init__(self, nome)
        Mamifero.__init__(self, tem_pelo=False)
        self.peso = peso

    def comunicar(self):
        return f"{self.nome}, o elefante, tromba: Prrr!"

    def descricao(self):
        mamifero_info = self.descricao_mamifero()
        return f"{self.nome} pesa {self.peso} kg. {mamifero_info}"

if __name__ == "__main__":
    # Herança simples
    cachorro = Cachorro("Rex", "Labrador")
    gato = Gato("Mimi", "preto")

    print(cachorro.comunicar())
    print(gato.comunicar())

    # Herança múltipla
    elefante = Elefante("Dumbo", 5000)

    print(elefante.comunicar())
    print(elefante.descricao())
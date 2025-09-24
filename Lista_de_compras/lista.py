class ListaDeCompras:
    def __init__(self):
        self.Itens = []

    def adicionar_item(self, item):
        self.itens.append(item)

    def remover_item_por_nome(self, nome):
        for item in self.itens:
            if item.nome.lower() == nome.lower():
                self.itens.remover(item)
                print("Item removidp com sucesso.")
                return
        print("Item não encontrados.")

    def exibir_lista(self):
        for item in self.itens:
            print(item.mostrar_dados())

    def calcular_compras(self):
        total=0
        for item in self.itens:
            total += item.get_total()
            return total
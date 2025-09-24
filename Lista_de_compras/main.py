from item import Item
from item_generico import ItemGenerico
from lista_de_compras import ListaDeCompras

def main()
    lista = ListaDeCompras()
    lista.adicionar_item(Item("Arroz", 2, 5.50))
    lista.adicionar_item(ItemGenerico("Feijão", 1, 7.20, "Grãos"))
    lista.adicionar_item(ItemGenerico("Açucar", 3, 2.30 "Adoçantes"))

    lista.exibir_lista()

    print("Total de compras: R$", lista.calcular_total_compra())

main()
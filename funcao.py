def lista_compras(*args):
    for indice, item in enumerate(args):
        print(f"{indice+1} - {item}")

lista_compras("Bolacha","Arroz","Suco","Feijão","Fruta")
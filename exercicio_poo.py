# print('Olá', end='?')
# print('Batata')
# def exibir_dados(**kwargs):
#     print(kwargs)
# exibir_dados(nome="Carlos", idade=30, cidade="São Paulo")
# Exercicio 1
def ficha_aluno(**kwargs):
    for chave, valor in kwargs_items():
        print(f"{chave}: {valor}")

ficha_aluno(nome="Anna",idade=17,curso="Matemática")



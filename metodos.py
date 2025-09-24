def maior_numero(*args):
    return print(max(args))
maior_numero(8,5,4,11,1,444,5,666,44,8)



from random import choice
def frase_animal (*args):
    adjetivos = ["feio", "bonito", "fedido", "alto", "louco"]
    for nome in args:
        print(f"0 {nome} é {choice(adjetivos)}")

frase_animal("Cavalo")
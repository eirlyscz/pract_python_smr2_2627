for c in range(1, 201):
    texto = ""
    if c % 3 == 0:
        texto += "pin"
    if c % 5 == 0:
        texto += "pon"
    print(texto or c)

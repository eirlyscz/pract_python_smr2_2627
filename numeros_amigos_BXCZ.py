def divisores(num):
    lista = []
    for x in range(1, num):
        if num % x == 0:
            lista.append(x)
    return lista


def amigos(a, b):
    if sum(divisores(a)) == b and sum(divisores(b)) == a:
        return True
    else:
        return False


numeros_amigos = []

for a in range(1, 1000001):
    for b in range(a + 1, 1000001):
        if amigos(a, b):
            numeros_amigos.append((a, b))

print(numeros_amigos)

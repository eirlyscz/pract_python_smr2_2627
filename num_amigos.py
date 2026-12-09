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


lista_amigos = []

for num_a in range(1, 1000001):
    suma_a = sum(divisores(num_a))

    if suma_a > num_a and suma_a <= 1000000:
        num_b = suma_a

        if amigos(num_a, num_b):
            lista_amigos.append((num_a, num_b))


print(lista_amigos)
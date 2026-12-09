#Dada una lista de números, crea otra solo con los pares y otra con los impares.
numeros = [12, 7, 4, 19, 2, 15, 8, 21]

pares = []
for n in numeros:
    if n % 2 == 0:
        pares.append(n)

impares = []
for n in numeros:
    if n % 2 != 0:
        impares.append(n)

print("Pares:", pares)
print("Impares:", impares)


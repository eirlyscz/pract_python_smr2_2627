#Pide números al usuario, guárdalos en una lista y muéstrala ordenada de menor a mayor y de mayor a menor.
numeros = []
cantidad = int(input("¿Cuántos números quieres?: "))

for i in range(cantidad):
    num = float(input("Introduce un número: "))
    numeros.append(num)

asc = sorted(numeros)
desc = sorted(numeros, reverse=True)

print("Lista original:", numeros)
print("Menor a mayor:", asc)
print("Mayor a menor:", desc)
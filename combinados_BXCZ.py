#Pide al usuario 5 nombres, guárdalos en una lista, y crea un diccionario con cada nombre y su número de letras.
nombres = []

for x in range(5):
    nombre = input("Introduce un nombre: ")
    nombres.append(nombre)

letras_por_nombre = {}

for nombre in nombres:
    letras_por_nombre[nombre] = len(nombre)

print("Lista de nombres:", nombres)
print("Diccionario:", letras_por_nombre)
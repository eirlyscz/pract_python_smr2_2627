import random

# Generamos 100 notas aleatorias entre 0 y 10 usando una comprensión de listas optimizada
notas = [random.randint(0, 10) for _ in range(100)]

# Contamos cuántos ceros hay antes de borrarlos
num_ceros = notas.count(0)
print(f"En mi lista tengo {num_ceros} ceros.")

# Forma optimizada de eliminar todos los ceros de golpe filtrando la lista
notas = [nota for nota in notas if nota != 0]

# Mostramos el resultado final y la nueva longitud de la lista
print(f"Longitud de la lista sin ceros: {len(notas)}")
print(notas)
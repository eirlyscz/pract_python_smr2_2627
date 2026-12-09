#Dado un diccionario de alumnos y notas, muestra la nota media, el alumno con mejor nota y quiénes han suspendido. 
notas = {
    "Ana": 8.5,
    "Luis": 4.2,
    "Marta": 9.3,
    "Carlos": 3.8,
    "Sofía": 6.7
}

suma = 0
mejor = ["", 0]
suspensos = []

for alumno, nota in notas.items():
    suma = suma + nota

    if nota > mejor[1]:
        mejor[0] = alumno
        mejor[1] = nota

    if nota < 5:
        suspensos.append(alumno)

media = suma / len(notas)

print("Nota media:", media)
print("Mejor nota:", mejor[0], mejor[1])
print("Suspensos:", suspensos)
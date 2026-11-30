cantidad = int(input("Cantidad de calificaciones: "))
calificaciones = []
suma = 0

print("Calificaciones:")
for i in range(cantidad):
    nota = float(input())
    calificaciones.append(nota)
    suma = suma + nota

promedio = suma / cantidad
print("Promedio:", f"{promedio:.2f}")

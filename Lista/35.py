cantidad = int(input("Cantidad de palabras: "))
palabras = []

print("Palabras:")
for i in range(cantidad):
    palabra = input()
    palabras.append(palabra)

print("Lista invertida:")
for i in range(len(palabras) - 1, -1, -1):
    print(palabras[i])

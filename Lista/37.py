cantidad = int(input("Cantidad de números: "))
lista = []

print("Lista:")
for i in range(cantidad):
    num = int(input())
    lista.append(num)

# Ordenamiento burbuja (sin usar sort)
for i in range(cantidad):
    for j in range(0, cantidad - i - 1):
        if lista[j] > lista[j + 1]:
            temporal = lista[j]
            lista[j] = lista[j + 1]
            lista[j + 1] = temporal

print("Lista ordenada:")
for num in lista:
    print(num)

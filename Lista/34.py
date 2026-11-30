cantidad = int(input("Cantidad de números: "))
lista = []

print("Lista:")
for i in range(cantidad):
    num = int(input())
    lista.append(num)

buscar = int(input("Número a buscar: "))
encontrado = False

for i in range(len(lista)):
    if lista[i] == buscar:
        print("El número", buscar, "se encuentra en la posición", str(i) + ".")
        encontrado = True
        break

if not encontrado:
    print("El número no se encuentra en la lista.")

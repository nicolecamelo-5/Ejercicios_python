cantidad = int(input("Cantidad de números: "))
lista = []

print("Lista:")
for i in range(cantidad):
    lista.append(int(input()))

mayor = lista[0]
segundo_mayor = lista[0]

for num in lista:
    if num > mayor:
        segundo_mayor = mayor
        mayor = num
    elif num > segundo_mayor and num != mayor:
        segundo_mayor = num

print("El segundo número mayor es:", segundo_mayor)

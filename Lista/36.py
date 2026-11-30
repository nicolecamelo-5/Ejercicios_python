cantidad = int(input("Cantidad de números: "))
lista = []
sin_repetidos = []

print("Lista:")
for i in range(cantidad):
    num = int(input())
    lista.append(num)

for num in lista:
    if num not in sin_repetidos:
        sin_repetidos.append(num)

print("Lista sin elementos repetidos:")
for num in sin_repetidos:
    print(num)

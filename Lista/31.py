cantidad = int(input("Cantidad de números: "))
numeros = []

print("Números:")
for i in range(cantidad):
    num = int(input())
    numeros.append(num)

mayor = numeros[0]
menor = numeros[0]

for num in numeros:
    if num > mayor:
        mayor = num
    if num < menor:
        menor = num

print("Mayor:", mayor)
print("Menor:", menor)

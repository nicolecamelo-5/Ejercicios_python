cantidad = int(input("Cantidad de números: "))
numeros = []
pares = 0
impares = 0

print("Números:")
for i in range(cantidad):
    num = int(input())
    numeros.append(num)

for num in numeros:
    if num % 2 == 0:
        pares = pares + 1
    else:
        impares = impares + 1

print("Pares:", pares)
print("Impares:", impares)

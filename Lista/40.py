cantidad = int(input("Cantidad de productos: "))
productos = []

print("Productos:")
for i in range(cantidad):
    producto = input()
    productos.append(producto)

print("Lista de compras:")
for i in range(len(productos)):
    print(str(i + 1) + ".", productos[i])

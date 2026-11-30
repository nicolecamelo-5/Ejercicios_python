compra = float(input("Valor de la compra: "))

if compra > 500000:
    descuento = compra * 0.10
else:
    descuento = 0

total_pagar = compra - descuento

print("Descuento: $" + str(int(descuento)))
print("Total a pagar: $" + str(int(total_pagar)))

palabra = input("Palabra: ")
vocales = "aeiouáéíóúAEIOUÁÉÍÓÚ"
contador = 0

for letra in palabra:
    if letra in vocales:
        contador = contador + 1

print("La palabra contiene", contador, "vocales.")

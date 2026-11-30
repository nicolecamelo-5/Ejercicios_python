edad = int(input("Edad: "))

if 0 <= edad <= 12:
    clasificacion = "Niño"
elif 13 <= edad <= 17:
    clasificacion = "Adolescente"
elif 18 <= edad <= 59:
    clasificacion = "Adulto"
else:
    clasificacion = "Adulto mayor"

print("Clasificación:", clasificacion)

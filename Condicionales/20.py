usuario_correcto = "admin"
clave_correcta = "Python123"

usuario = input("Usuario: ")
clave = input("Contraseña: ")

if usuario == usuario_correcto and clave == clave_correcta:
    print("Acceso concedido.")
else:
    print("Acceso denegado.")

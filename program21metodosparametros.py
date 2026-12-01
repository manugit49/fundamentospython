#declaramos los métodos
def saludar(nombre):
    print(f"Qué tal estás hoy, {nombre}???")
def mostrarDatos(dia, mes):
    print(f"Hoy es {dia} de {mes}")

#Iniciamos nuestro programa
print("Ejemplo métodos parámetros")
usuario = input("Dime tu nombre: ")
saludar(usuario)
mostrarDatos("lunes", "noviembre")
print("Fin del programa")


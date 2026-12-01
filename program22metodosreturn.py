#Métodos de acción
def convertirMayusculas(texto):
    return texto.upper()

def convertirMinusculas(texto):
    return texto.lower()

#Metodo para mostrar un menu
def mostrarMenu():
    print("1.- Convertir a mayusculas")
    print("2.- Convertir a minusculas")
    print("Introduzca su opción deseada")

#Ejecución del programa
print("Métodos return")
valor = input("Dame un texto cualquiera: ")
mostrarMenu()
opcion = int(input())
if (opcion == 1):
    valor = convertirMayusculas(valor)
elif (opcion == 2):
    valor = convertirMinusculas(valor)
print(f"Valor: {valor}")
print("Fin de programa")
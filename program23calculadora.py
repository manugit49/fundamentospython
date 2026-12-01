#Programa calculadora
#Pediemos al usuario dos numeros
#Mostraremos un menu con las operaciones disponibles
    #1.- Sumar
    #2.- Restar
    #3.- Multiplicar

#Tendremos funciones/métodos return para cada una de las operaciones
def sumar(numero1, numero2):
    suma = numero1 + numero2
    return suma

def restar(numero1, numero2):
    resta = numero1 - numero2
    return resta

def multiplicar(numero1, numero2):
    multiplicacion = numero1 * numero2
    return multiplicacion

def mostrarMenu():
    print("0.- Salir")
    print("1.- Sumar")
    print("2.- Restar")
    print("3.- Multiplicar")
    print("Seleccione una opcion")

#Ejecucion del programa principal
#Petición de dos números al usuario

print("Programa calculadora")
num1 = int(input("Dame número 1: "))
num2 = int(input("Dame número 2: "))
mostrarMenu()
opcion = int(input())
resultado = 0

while(opcion != 0):
    if (opcion == 1):
        resultado = sumar(num1, num2)
    elif (opcion == 2):
        resultado = restar(num1, num2)
    elif (opcion == 3):
        resultado = multiplicar(num1, num2)
    print(f"El resultado es: {resultado}")
    mostrarMenu()
    opcion = int(input())
print("Fin del programa")



#el import debe ser lo primero de nuestra app program
#import libreria24calculadora
#queremos multiplicar
#libreria24calculadora.multiplicar(4, 5)

#from libreria24calculadora import multiplicar
#multiplicar(4, 5)
#from math import pow
#pow(2, 4)

from libreria24calculadora import multiplicar, sumar, restar, mostrarMenu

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
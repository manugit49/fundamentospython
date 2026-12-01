#Programa que mete unos numeros por teclado hace la suma de los numeros, la media,
#el numero de numeros pares, el de impares, y la suma de ambos tipos de numeros(pares e impares)
texto_numero = input("Introduzca un numero: ")
suma = 0
media = 0
pares = 0
impares = 0
suma_pares = 0
suma_impares = 0
while (not texto_numero.isdigit()):
    print("Error, no es un número. Has de volver de introducir un número. Gracias, majo!!")
    texto_numero = input("Introduzca un numero: ")
longitud = len(texto_numero)
for i in range(longitud):
    letra = texto_numero[i]
    numero = int(letra)
    suma += numero
    if(numero % 2 == 0):
        pares += 1
        suma_pares += numero
    else:
        impares += 1
        suma_impares += numero
media = suma / longitud
print(f"La cantidad de digitos de numero introducido es {longitud}")
print(f"la suma de los numeros introducidos es {suma}")
#Calculo de la media, reduciendo a dos decimales
print(f"la media de los numeros introducidos es {media:.2f}".rstrip('0').rstrip('.'))
print(f"la cantidad de los numeros pares es {pares}")
print(f"la cantidad de los numeros impares es {impares}")
print(f"la suma de los numeros pares es {suma_pares}")
print(f"la suma de los numeros impares es {suma_impares}")
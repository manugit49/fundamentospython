print("Sumar texto con números")
#queremos recuperar el texto con los numeros
texto_numeros = input("Introduce numeros: ")
suma = 0
longitud = len(texto_numeros)
for i in range(longitud):
    #recuperamos cada letra del texto
    letra = texto_numeros[i]
    #convertimos cada letra a numeo
    numero = int(letra)
    #vamos sumando cada numero al anterior
    suma += numero
print(f"La suma de los numeros es {suma}")
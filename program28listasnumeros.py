#Programa que pide números al usuario
##Seguirá pidiendo números hasta que el usuario introduzca un 0
##Introduzca un número: 9
#Tienes 1 números guardados
##Introduzca un número: 5
#Tienes 2 números guardados
##cuando el usuario ponga 0, se mostrará la lista de números introducidos
#y el número máximo y mínimo de la lista
print("Programa que pide números al usuario")

numero = int(input("Introduzca un número: "))
lista_numeros = []
while(numero != 0):
    #guardamos el numero en la lista
    lista_numeros.append(numero)
    print(f"Tienes {len(lista_numeros)} números guardados")
    #Se sigue pidiendo números mientras el usuario no introduzca un 0
    numero = int(input("Introduzca un número: "))

#Al salir del bucle while tendremos ya la lista entera de números tras introducir el 0
print("Lista de números introducidos: ", lista_numeros)
#Número mayor
print("El número mayor es ", max(lista_numeros))
#Número menor
print("El número menor es ", min(lista_numeros))
print("------DE MANERA ORDENADA ASCENDENTE-------")
lista_numeros.sort()
print("Lista de números introducidos: ", lista_numeros)
menor = lista_numeros[0]
mayor = lista_numeros[len(lista_numeros) - 1]
print("El número mayor es ", mayor)
print("El número menor es ", menor)
print("------DE MANERA ORDENADA DESCENDENTE-------")
lista_numeros.sort(reverse=True)
print("Lista de números introducidos: ", lista_numeros)
menor = lista_numeros[0]
mayor = lista_numeros[len(lista_numeros) - 1]
print("El número mayor es ", mayor)
print("El número menor es ", menor)
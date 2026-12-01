print("Ejemplos de listas")
lista_numeros = [5, 7, 12, 8, 11, 6]
lista_nombres = ["Luis", "Ana", "Isaac", "Maribel", "Julián", "Hortensia"]
#Podemos acceder a los datos mediante su posición
print(f"Primer nombre: {lista_nombres[0]}")
#Podemos añadir un elemento al final
lista_nombres.append("Javier")
print(f"Último nombre: {lista_nombres[6]}")
#Longitud de los datos
longitud = len(lista_nombres)
print(f"Número de elementos en nombres: {longitud}")
##Insertar nombres en una posición determinada mediante insert
lista_nombres.insert(0, "El lider")
print("Primer elemento de nombres: ", lista_nombres[0])
print(lista_nombres)
print("Segundo elemento de nombres: ", lista_nombres[1])
print(lista_nombres)
#Eliminar por un objeto
lista_nombres.remove("Ana")
print("Segundo elemento de nombres: ", lista_nombres[1])
print(lista_nombres)
#Eliminamos por un objeto, si no lo encuentra lanza error
lista_nombres.remove("Isaac")
print("Tercer elemento de nombres: ", lista_nombres[2])
#Podemos eliminar por posición, si el indice no existe,lanza error
lista_nombres.pop(0)
print(lista_nombres)
#Podemos eliminar un rago de elementos
del lista_nombres[1:2]
print(lista_nombres)
#Podemos borrar toda la lista
lista_nombres.clear()
print(lista_nombres)
lista_numeros = [5, 7, 12, 8, 11, 6]
#Ordenamos la lista de forma ascendente
lista_numeros.sort()
print("-----------NUMEROS ASCENDENTE----------------")
print(lista_numeros)
#Ordenamos la lista de forma descendente
lista_numeros.sort(reverse=True)
print("-----------NUMEROS DESCENDENTE----------------")
print(lista_numeros)
print(f"FIN DE PROGRAMA")
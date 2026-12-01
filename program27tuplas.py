print("Ejemplo de tuplas")
productos = ("Leche", "Cacao", "Avellanas", "Azúcar")
print(f"Primer producto: {productos[0]}")
print(productos)
print(f"Numero de productos: {len(productos)}")
#No podemos editar, es inmutable la tupla
#productos[0] = "Leche desnatada"
#del productos[0]
#Podemos recorrer todos los elementos de un cojnjunto
for i in range(len(productos)):
    dato = productos[i]
    print(f"- {dato}")
#Tenemos bucles de referencia
print("\n")
print("Recorremos la tupla con un bucle for con valor por referencia")
print("\n")
for dato in productos:
    print(f"- {dato}")
print("Fin de programa")
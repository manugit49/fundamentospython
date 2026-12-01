#Aplicacion en la que iremos introduciendo textos numéricos, por ejemplo 6 datos o los que se quieran
#Mediante un método, recibiremos el texto ej. "1234" y devolveremos la suma (10)
#al final, mostraremos cada número introducido con su suma
# - "1234": 10
# - "567": 18
def sumar_numeros(texto):
    suma = 0
    for i in range(len(texto)):
        letra = texto[i]
        numero = int(letra)
        suma += numero
    return suma

print("Ejercicio de suma de números en listas")
textos = []

print("---------INTRODUCCIÓN DE LOS TEXTOS NUMÉRICOS---------")
cantidad = 6
#for i in range(1, cantidad):
#    contenido = input("Introduzca un texto númerico: ")
#    textos.append(contenido)

#VERSION 2
while(len(textos) < cantidad):
    contenido = input("Introduzca un texto númerico: ")
    #preguntamos si el usuario ya ha introducido textos repetidos
    if(contenido in textos):
        print(f"{contenido} ya se ha introducido")
    else:
        textos.append(contenido)
print("\n")
print("---------SUMA DE LOS VALORES DE LOS TEXTOS---------")
print("\n")
for texto in textos:
    suma = sumar_numeros(texto)
    print(f"- '{texto}': {suma}")
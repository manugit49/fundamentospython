print("Programa variables")#mostrar por pantalla
#Esto es un comentario
#Atajo para comentar en bloque: Ctrl + K + C
#Atajo para descomentar en bloque: Ctrl + K + U
#Las variavles se declaran sin tipado
numero = 99#se convierte en numero
texto = "mi texto"#se convierte en texto
#Concatenacion usando la coma
print("El texto es", texto)
print("El número es", numero)
#Concatenacion usando el + en el texto
print("El texto es " + texto)
#print("El numero es " + numero)
#Traceback (most recent call last):
#   File "c:\Users\Tardes\Documents\PYTHON\fundamentos\program01variable.py", line 13, in <module>
#     print("El numero es " + numero)
#           ~~~~~~~~~~~~~~~~^~~~~~~~
# TypeError: can only concatenate str (not "int") to str

otrotexto=(f"El texto es {texto}")
print(otrotexto)

print(f"El numero es {numero}")
#FUNCIONES DE CONVERSION
#convertir un numero a texto
print("5" + str(numero))

numero = "55"
suma=int(numero) + 1
print(suma)
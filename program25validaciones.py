import libreria25validaciones as validar
#from libreria25validaciones import validarEmail, getLetraDni, comprobarDni

#Programa que pide a un usuario un email y el dni para validar
print("Programa validaciones")
email = input("Introduzca su email: ")
resultado = validar.validarEmail(email)
if(resultado):
    print("El email es válido")
else:
    print("El email no es válido")
print("Fin del programa")

#envio de numero de dni y devolverá la letra
numeros_dni = int(input("Introduce un dni: "))
letra = validar.getLetraDni(numeros_dni)
print(f"La letra del numero de dni {numeros_dni} es: {letra}")

#validación del dni completo

dni = input("Introduce un dni: ")
validez = validar.comprobarDni(dni)
if(validez):
    print("El dni es válido")
else:
    print("El dni no es válido")

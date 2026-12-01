from libreria25validaciones import validarEmail, getLetraDni, comprobarDni

#Programa que pide a un usuario un email y el dni para validar
email = input("Introduzca su email: ")
resultado = validarEmail(email)
if(resultado):
    print("El email es válido")
else:
    print("El email no es válido")

#envio de numero de dni y devolverá la letra
dni = input("Introduce un dni: ")
numeros_dni = dni[0:8]
letra = getLetraDni(numeros_dni)
print(f"La letra del numero de dni {numeros_dni} es: {letra}")

#validación del dni completo

dni = numeros_dni + letra
validez = comprobarDni(dni)
if(validez):
    print("El dni es válido")
else:
    print("El dni no es válido")

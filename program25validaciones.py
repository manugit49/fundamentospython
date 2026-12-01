from libreria25validaciones import validarEmail, getLetraDni

#Programa que pide a un usuario un email y el dni para validar
email = input("Introduzca su email: ")
resultado = validarEmail(email)
if(resultado):
    print("El email es válido")
else:
    print("El email no es válido")

#envio de numero de dni y devolverá la letra
dni = input("Introduce un dni: ")
numeros_dni = int(dni[0:8])
letra = getLetraDni(numeros_dni)
print(f"La letra del numero de dni {numeros_dni} es: {letra}")





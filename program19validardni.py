#Programa que pide un dni por teclado yvalida si es el texto del dni es correcto
dni = input("Introduce un dni: ")
letras = "TRWAGMYFPDXBNJZSQVHLCKE"
if len(dni) != 9:
    print("el numero debe tener 9 caracteres")
elif dni[0:8].isdigit() and dni[8:9].isalpha():
    numeros_dni = int(dni[0:8])
    letra_dni = dni[8:9]  
    resto = numeros_dni % 23
    letra_calculada = letras[resto]

    if letra_calculada == letra_dni:
        print(f"Letra del dni: {letra_dni}, resto: {resto}...")
        print(f"La {letra_dni} corresponde al valor {letras.find(letra_dni)}")
        print("El dni es correcto")
    else:
        print(f"Letra del dni {letra_dni}, resto: {resto}...")
        print(f"La {letra_dni} corresponde al valor {letras.find(letra_dni)}")
        print("El dni es incorrecto")
print("Fin del programa")



def validarEmail(email):
    if email.find("@") == -1:
        print("No existe @ en el email")
    #Que el email tenga un punto
    elif email.count(".") == 0:
        print("No existe punto (.) en el email")
    #Que no haya @ ni al inicio ni al final
    elif email.startswith("@") or email.endswith("@"):
        print("El email no puede comenzar ni finalizar con @")
    #Que no haya . ni al inicio ni al final
    elif email.find(".") == 0 or email.endswith("."):
        print("No puede punto al inicio o al final")
    #Que el email tenga solo una @
    elif email.count("@") > 1:
        print("El email solo puede tner un @")
    #Que exista un punto después del arroba
    elif email.rfind("@") > email.rfind("."):
        print("Debe existir un punto despues del @")
    else:
        # mespada.llargues@gmail.com
        #recuperamos la posición del último punto
        ultimo_punto = email.rfind(".")
        #recuperamos el dominio
        dominio= email[ultimo_punto + 1:]
        #longitud del dominio
        longitud = len(dominio)
        if (longitud >= 2 and longitud <= 4):
            return True
        else:
            print("El dominio debe ser de 2 a 4 caracteres")
    return False

def getLetraDni(numero):
    if len(numero) != 8:
        print("el numero debe tener 8 caracteres")
    elif numero.isdigit():
        numero = int(numero)
        resto = numero % 23
        letra_calculada = letras[resto]
        return letra_calculada

def comprobarDni(dni):
    print(len(dni))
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
            return True
        else:
            print(f"Letra del dni {letra_dni}, resto: {resto}...")
            print(f"La {letra_dni} corresponde al valor {letras.find(letra_dni)}")
            return False


letras = "TRWAGMYFPDXBNJZSQVHLCKE"
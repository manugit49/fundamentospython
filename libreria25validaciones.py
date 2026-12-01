def validarEmail(email):
    if email.find("@") == -1:
        return False
    #Que el email tenga un punto
    elif email.count(".") == 0:
        return False
    #Que no haya @ ni al inicio ni al final
    elif email.startswith("@") or email.endswith("@"):
        return False
    #Que no haya . ni al inicio ni al final
    elif email.find(".") == 0 or email.endswith("."):
        return False
    #Que el email tenga solo una @
    elif email.count("@") > 1:
        return False
    #Que exista un punto después del arroba
    elif email.rfind("@") > email.rfind("."):
        return False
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
            return False
    

def getLetraDni(numero):
    #if len(numero) != 8:
    #elif numero.isdigit():
        resto = numero % 23
        letra_calculada = letras[resto]
        return letra_calculada

def comprobarDni(dni):
    numeros_dni = int(dni[0:8])
    letra_dni = dni[8:9]  
    resto = numeros_dni % 23
    letra_calculada = letras[resto]

    if letra_calculada == letra_dni:
        return True
    else:
        return False


letras = "TRWAGMYFPDXBNJZSQVHLCKE"
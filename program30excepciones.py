def controlErrores():
    try:
        numero = int(input("Dame numero:"))
        print(f"Su numero es {numero}")
        numero2= int(input("Dame un divisor:"))
        division = numero / numero2
        print(f"El resultado de la division es {division}") 
    except ValueError:
        print("No has introducido números")
    except ZeroDivisionError:
        print("No se puede dividir entre 0")
    except:
        print("Mou, tenemos un problema")
    finally:
        print("Este es el final, con error o sin el")

#Programa de ejecución
print("Control de excepciones")
controlErrores()
print("Fin del programa")

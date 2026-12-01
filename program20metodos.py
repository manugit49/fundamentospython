#U program con métodos se separa entre la declaració
#de los métodos y la ejecución del programa
#1) La declaración de métodos (va arriba)

#En Python, si importa el orden en este sentido
def primerMetodo():
    #Este códgo nunca se ejecutará
    #No sirve de nada si no lo llamamos
    print("Soy el primer método")
def segundoMetodo():
    print("Soy el segundo método del program")
#2) La ejecución del programa (va abajo)
#Esta es la ejecución de nuestro program
print("Ejemplo de métodos Python")
primerMetodo()
segundoMetodo()
primerMetodo()
primerMetodo()
print("Fin del programa")
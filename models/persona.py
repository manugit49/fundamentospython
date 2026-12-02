class Persona:
    #Constructor de la clase Persona
    def __init__(self, nombre, ape, anyo, pais):
        #Aqui declaramos las propiedades
        self.nombre = nombre
        self.apellidos = ape
        self.anyoNacimiento = anyo
        self.pais= pais
        self.__peso = 70 #el programa no puede acceder pero la persona sí

#Métodos de la clase Persona. #'self' será un parámetro forzoso aunque no se llegue a usar dentro
#self siempre es obligatoriamente el primer parametro de los métodos si hay mas de uno
    def __str__(self):
        return f"{self.nombre} , Edad: {self.getEdad()}"

    def __metodoPrivado(self):
        print("Método privado solo para Persona")

    def getNombreCompleto(self, descripcion):
        self.__metodoPrivado() #llamamos al método privado desde un método público. es decir, internamente si se puede utilizar, dentro de Persona
        print(f"Peso: {self.__peso}") #accedemos a un atributo privado desde un método público. es decir, internamente si se puede utilizar, dentro de Persona
        return self.nombre + " " + self.apellidos + " " + descripcion

    def getEdad(self):
        return 2026 - self.anyoNacimiento

    
        
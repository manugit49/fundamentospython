#importamos la clase Persona
#Norrmalmente, cuando son clases, se utiliza la sintaxis from, cuando son librerias, se utiliza la sintaxis import
from models.persona import Persona
print("Programa de personas")
#creamos una persona
person = Persona("Alumno", "Python", 1996, "Suiza")
person1 = Persona("Alberto", "Feijoo", 1964, "España")
person2 = Persona("Pedro", "Sánchez", 1972, "España")
lista = [person, person1, person2]
for p in lista:
    print(p)
print("---------------------")
#Accedemos a sus propiedades
#print(f"Peso: {person.__peso}")#no es accesible para el programa al ser un atributo privado
#print(person.__metodoPrivado())#no es accesible para el programa al ser un método privado

#EDITAMOS SUS PROPIEDADES
#person.nombre = "Alumno"
#person.apellidos = "Python"
#person.pais = "España"
#person.anyoNacimiento = 1999

#MOSTRAR DATOS DE LA PERSONA
#print(person.getNombreCompleto("un valor de descripción"))
#print(f"Pais: {person.pais}, Año nacimiento: {person.anyoNacimiento}")
#print(f"Edad: {person.getEdad()}")
#print("Fin de programa")
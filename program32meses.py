
from models.mes import Mes
print("Programa que muestra información de meses del año pedidos al usuario")
tupla_meses = ("ENERO", "FBERERO", "MARZO", "ABRIL")
meses = []

#Pedimos los datos de los meses
#for i in range(1, 5):
for elem in tupla_meses:
    #nombre = input("Nombre del mes: ")
    maxima = int(input(f"Temperatura máxima de: {elem}: "))
    minima = int(input(f"Temperatura mínima de: {elem}: "))
    #Creamos nuevo objeto mes
    #mes = Mes(nombre, maxima, minima)
    mes = Mes()
    #mes.calcularMedia()
    mes.nombre = elem
    mes.maxima = maxima
    mes.minima = minima
    meses.append(mes)
print("-----------Datos almacenados-------------")
#Mostramos la información de todos los meses introucida por el usuario
for mes in meses:
    print(f"Nombre: {mes.nombre}, Máxima: {mes.maxima}, Mínima: {mes.minima}, Media: {mes.calcularMedia()}")




    

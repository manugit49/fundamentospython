print("Programa que muestra información de meses del año pedidos al usuario")
from models.mes import Mes
meses = []

#Pedimos los datos de los meses
for i in range(1, 5):
    nombre = input("Nombre del mes: ")
    maxima = int(input("Temperatura máxima: "))
    minima = int(input("Temperatura mínima: "))
    mes = Mes(nombre, maxima, minima)
    mes.calcularMedia(maxima, minima)
    meses.append(mes)

#Mostramos la información de todos los meses introucida por el usuario
for mes in meses:
    print(mes)




    

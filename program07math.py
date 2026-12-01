print("Ejemplo libreria math")
#sintaxis con libreria
# import math
# num1 = 20
# num2 = 4
# potencia = math.pow(num1, num2)
# tangente = math.atan(num1)
# cosa =math.hypot(num2)
# print(f"Potencia {num1} y {num2} = {potencia}")
# print(f"tangente: {num1} = {tangente}")
# print(f"Hipotenusa {num1} : {cosa}")
# print("Fin de programa")
# sintaxis con from
from math import pow, atan, hypot
num1 = 20
num2 = 4
potencia = pow(num1, num2)
tangente = atan(num1)
cosa = hypot(num2)
print(f"Potencia {num1} y {num2} = {potencia}")
print(f"tangente: {num1} = {tangente}")
print(f"Hipotenusa {num1} : {cosa}")
print("Fin de programa")
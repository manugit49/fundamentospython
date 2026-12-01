print("**********Calculo día semana*********")
print("Introduzca un dia: ")
dia = int(input())
print("Introduzca un mes: ")
mes = int(input())
# la siguiente instrucción funciona igual al pedir pero no hace salto de linea
anyo = int(input("Introduzca un año: "))

# Ajuste para Zeller: enero y febrero se tratan como meses 13 y 14 del año anterior
if mes == 1 or mes == 2:
    mes += 12
    anyo -= 1

# Paso Zeller: (mes + 1) * 3 // 5
paso1 = int((mes + 1) * 3 / 5)

paso2 = anyo // 4

paso3 = anyo // 100

paso4 = anyo // 400

paso5 = dia + (mes * 2) + anyo + paso1 + paso2 - paso3 + paso4 + 2

paso6 = paso5 // 7

resultado = paso5 - (paso6 * 7)

diasemana = ""

# Evaluar día de la semana según paso7 (0=Sábado, 1=Domingo, ..., 6=Viernes)
if (resultado == 0):
    diasemana = "Sábado"
elif (resultado == 1):
    diasemana = "Domingo"
elif (resultado == 2):
    diasemana = "Lunes"
elif (resultado == 3):
    diasemana = "Martes"
elif (resultado == 4):
    diasemana = "Miércoles"
elif (resultado == 5):
    diasemana = "Jueves"
elif (resultado == 6):
    diasemana = "Viernes"

print(f"El día de la semana es: {diasemana}")
print("*******FIN DEL PROGRAMA*******")












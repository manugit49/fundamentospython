print("********Calculo de datos por horas trabajadas*******")
print("Introduzca horas trabajadas")
horas = int(input())
print("Precio por hora")
precio_hora = int(input())
importe_total = 0
horas_extra = 0
importe_extra = 0
if(horas > 36):
    horas_extra = horas - 36
importe_extra = horas_extra * (precio_hora + 2)
importe_total = (36 * precio_hora) + (importe_extra)
print("---------Informe factura------------")
print(f"Horas totales trabajadas: {horas}")
print(f"Importe: {importe_total}")
print(f"Horas extra: {horas_extra}")
print(f"importe extra: {importe_extra}")
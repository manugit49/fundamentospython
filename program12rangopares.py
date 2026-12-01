print("Mostrar el rango de números comprendidos entre 2 dados mostrando solo los números pares")
num_inicio = int(input("Introduzca un numero de inicio: "))
num_final = int(input("Introduzca un numero final: "))

if(num_inicio > num_final):
    print(f"El valor de inicio {num_inicio} debe ser menos al final ({num_final})")
else:
    for i in range(num_inicio, num_final):
        if (i % 2 == 0):
            print(f"{i}")
print("Fin de programa")
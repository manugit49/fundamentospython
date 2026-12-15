from oracle47accionesempleados import ConexionOracleEmpleados
print("Programa que edita empleados")

print("1.- Modificar salario del empleado por ID")
print("2.- Eliminar empleado por ID")
print("3.- Modificar salario empleados por numero de departamento")

opcion = int(input("Elija una acción: "))
oracle = ConexionOracleEmpleados()
if(opcion == 1):
    id = int(input("Introduzca ID del empleado: "))
    salario = int(input("Introduzca salario: "))
    respuesta = oracle.updateSalarioEmpleado(id, salario)
elif(opcion == 2):
    id = int(input("Introduzca ID del empleado: "))
    respuesta = oracle.deleteEmpleado(id)
else:
    iddept = int(input("Introduzca ID del departamento del empleado: "))
    salario = int(input("Introduzca salario: "))
    respuesta = oracle.updateSalarioEmpDeptno(iddept, salario)
print(f"Registros afectados: {respuesta}")
print("Fin del programa")

    



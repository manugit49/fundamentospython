from oracle47accionesempleados import ConexionOracleEmpleados
print("Programa que edita empleados")

print("1.- Modificar salario del empleado por ID")
print("2.- Eliminar empleado por ID")
print("3.- Modificar salario empleados por numero de departamento")

opcion = int(input("Elija una acción: "))
oracle = ConexionOracleEmpleados()
if(opcion == 1):
    #Pedimos el ID del empleado
    id = int(input("Introduzca ID del empleado: "))
    #Pedimos el salario del empleado
    salario = int(input("Introduzca salario: "))
    respuesta = oracle.updateSalarioEmpleado(id, salario)
    print(f"Registros modificados: {respuesta}")
elif(opcion == 2):
    id = int(input("Introduzca ID del empleado: "))
    respuesta = oracle.deleteEmpleado(id)
    print(f"Registros eliminados: {respuesta}")
elif(opcion == 3):
    iddept = int(input("Introduzca ID del departamento del empleado: "))
    #salario = int(input("Introduzca salario: "))
    incremento = int(input("Introduca incremento: "))
    #respuesta = oracle.updateSalarioEmpDeptno(iddept, salario)
    respuesta = oracle.updateSalarioEmpDeptno(iddept, incremento)
    print(f"Empleados modificados: {respuesta}")
#print(f"Registros afectados: {respuesta}")
print("Fin del programa")

    



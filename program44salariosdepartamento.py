import oracledb
print("Incremento salarial en departamento")
connection = oracledb.connect(user="system",password="oracle",dsn="localhost/xe")
cursor = connection.cursor()
sql = "select * from DEPT"
cursor.execute(sql)
incremento = int(input("Introducir incremento: "))
#Mostramos los datos de los departamentos
listaids = []
contador = 1
for id, nombre, localidad in cursor:
    #nos interesa el id del departamento
    listaids.append(id)
    print(f"{contador} - {nombre} - {localidad}")
    contador += 1
print("Seleccione una opción de departamento")
opcion = int(input())
cursor.close()

sql = "update emp set salario = salario + :incremento where dept_no=:id"
iddept = listaids[opcion - 1]
cursor = connection.cursor()
cursor.execute(sql, (incremento, iddept, ))
registros = cursor.rowcount
print(f"Registros afectados: {registros}")
connection.commit()
cursor.close()
connection.close()
print("Fin de programa")



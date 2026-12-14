import oracledb
print("Plantilla por turnos")
connection = oracledb.connect(user="system",password="oracle",dsn="localhost/xe")

cursor = connection.cursor()

sql = "select distinct TURNO from plantilla"

cursor.execute(sql)
#Almacenamos los turnos en una lista
lista_turnos = []
contador = 1
for row in cursor:#cuando solo es un campo se recorre row[0]
    lista_turnos.append(row[0])
    print(f"{contador} - {row[0]}")
    contador += 1
cursor.close()
print("Seleccione una opcion: ")
opcion = int(input())
turno = lista_turnos[opcion - 1]
sql = "select apellido from plantilla where turno=:turno"
cursor = connection.cursor()
cursor.execute(sql, (turno, ))
for row in cursor:
    print(f"{row[0]}")
cursor.close()
connection.close()
print("Fin del programa")


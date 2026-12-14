import oracledb

connection = oracledb.connect(user="system",password="oracle",dsn="localhost/xe")

cursor = connection.cursor()

data = input("Introduzca inscripción para eliminar enfermo: ")
sql = f"delete from enfermo where inscripcion = {data}"

cursor.execute(sql)

#Lo unico que cambia es que no recorremos filas
#Solo recuperamos cuantos registros hn sido afectados
registros = cursor.rowcount
print(f"Registros afectados: {registros}")
#despues de eliminar, hacemos los cambios permanentes. commi si s desea hacerlo y rollback si no
connection.commit()
#El cursor se cierra para poderse volver a usar para la siguiente consulta
cursor.close()
#a continuacion, queremos mostrar los enfermos
sql = "select * from enfermo"
#recuperamos otro cursor en la misma variable y ejecutamos la otra consulta
cursor = connection.cursor()
cursor.execute(sql)
for enfermo in cursor:
    print(f"Inscripción: {enfermo[0]}, Apellido: {enfermo[1]}")    
cursor.close()
connection.close()
print("Fin de programa")
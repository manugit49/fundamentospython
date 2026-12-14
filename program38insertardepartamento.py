import oracledb

connection = oracledb.connect(user="system",password="oracle",dsn="localhost/xe")

cursor = connection.cursor()

id = input("Id: ")
nombre = input("Nombre: ")
localidad = input("Localidad: ")
sql = f"insert into dept values ({id}, '{nombre}', '{localidad}')"
cursor.execute(sql)


registros = cursor.rowcount
print(f"Registros afectados: {registros}")

connection.commit()
cursor.close()

#mostramos los datos
sql = "select * from dept"

cursor = connection.cursor()
cursor.execute(sql)

for depart in cursor:
    print(f"Id: {depart[0]}, - Nombre: {depart[1]}, - Localidad: {depart[2]}")

cursor.close()
connection.close()
print("Fin del programa")

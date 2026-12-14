import oracledb
connection = oracledb.connect(user="system",password="oracle",dsn="localhost/xe")

data = input("Introduzca un Id de departamento ")
cursor = connection.cursor()

sql = f"select * from DEPT where dept_no={data}"

cursor.execute(sql)

#Al estar buscando por PK, solo nos puede devolver una fila (fetchone())
row = cursor.fetchone()

#preguntamos si tenemos datos
if(not row):
    print(f"No existe el departamento {data}")
else:
    print(f"Nombre: {row[1]}, Localidad: {row[2]}")

cursor.close()
connection.close()
print("Fin de programa")
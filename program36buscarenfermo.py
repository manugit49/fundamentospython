import oracledb

connection = oracledb.connect(user="system",password="oracle",dsn="localhost/xe")

data = input("Introduzca la inscripcion del enfermo: ")
cursor = connection.cursor()
sql = f"select * from ENFERMO where inscripcion = {data}"
cursor.execute(sql)
#al ser inscripcion PK, devuleve solo un registro y no hay que buscar por bucle for
row = cursor.fetchone()

if(not row):
    print(f"No se ha encontrado registro con la inscripcion {data}")
else:
    print(f"Apellido: {row[1]}, Direccion: {row[2]}, Fecha nacimiento: {row[3]}, Sexo: {row[4]}, NSS: {row[5]}")
    #print(f"Apellido: {row[1]}\nDireccion: {row[2]}\nFecha nacimiento: {row[3]}\nSexo: {row[4]}\nNSS: {row[5]}")
cursor.close()
connection.close()
print("Fin de programa")

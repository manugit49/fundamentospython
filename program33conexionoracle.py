#lo primero, importar nuestra libreria
import oracledb
#tenemos un objeto connection que nos pedira user
#password y servidor/bbdd
connection = oracledb.connect(user="system",password="oracle",dsn="localhost/xe")
print("Conectados a Oracle")

#se almacenan asconsultas, dentro de variable cursor, y se creana patir de un connection
sql = "select * from DEPT"
#Creamos un cursor para ejecutar la consulta
cursor = connection.cursor()
cursor.execute(sql)
#Almacenamos los datos en una fila
row = cursor.fetchone()
#dibujamos la primera fila
print(row)
row = cursor.fetchone()
#dibujamos la segunda fila
print(row)
row = cursor.fetchone()
#dibujamos la tercera fila
print(row)
#como norma debemos liberr las conexiones sobre la bbdd cuando hemos terminado
cursor.close()
connection.close()
print("Fin de programa")
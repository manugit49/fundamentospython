import oracledb

connection = oracledb.connect(user="system",password="oracle",dsn="localhost/xe")

cursor = connection.cursor()
sql = "select * from DEPT"
cursor.execute(sql)

#Se puede recorrer con vvariables las columnas con bucle for
for numero, nombre, localidad in cursor:
    print(f"Id: {numero}, Nombre: {nombre}, Localidad: {localidad}")
    
#Para recorrer un cursor se utiliza bucles for
for row in cursor:
    print(row)
    #podemos acceder a los datos de cada columna
    #de la fila de forma individual
    #en oracle, se realiza con el indice de la columna
    #de la consulta
    print(row[2]) #localidad ddibjuaria la tercera columna,
    #En otra bbdd si que se puede acceder por nombre de columna
    #nombre = row.DNOMBRE
cursor.close()
connection.close()
print("Fin de programa")
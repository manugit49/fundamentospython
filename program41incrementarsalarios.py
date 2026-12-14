import oracledb

connection = oracledb.connect(user="system",password="oracle", dsn="localhost/xe")

cursor = connection.cursor()

oficio = input("Introduzca el oficio: ")
incremento = int(input("Introduzca el incremento: "))

#como buena praxis, comprobar mayusculas porque oracle es case sensitive
sql = "update emp set salario = salario + :incremento where upper(oficio) = upper(:oficio)"

cursor.execute(sql, (incremento, oficio,))

registros = cursor.rowcount
print(f"Registros afectados: {registros}")
connection.commit()
cursor.close()

#mostramos los datos de los empleados del oficio introducido
cursor = connection.cursor()

sql= "select * from emp where oficio = :oficio"
cursor.execute(sql, (oficio,))

for row in cursor:
    print(f"Apellido: {row[1]}, Oficio: {row[2]}, Salario: {row[5]}")

cursor.close()
connection.close()
print("Fin del programa")

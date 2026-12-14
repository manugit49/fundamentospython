import oracledb
print("Buscador empleado departamento con parámetros")
connection = oracledb.connect(user="system",password="oracle", dsn="localhost/xe")

cursor = connection.cursor()

iddept = int(input("Introducir un ID: "))
sql = "select * from emp where dept_no = :param1"#:param1, representa la posicion, se podria llamar por ej "pepito"
cursor.execute(sql, (iddept,))

for row in cursor:
    print(f"Apellido: {row[1]} - Oficio: {row[2]} - Salario: {row[5]}")

cursor.close()
connection.close()
print("Fin del programa")
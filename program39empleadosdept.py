import oracledb
print("Buscador empleado departamento")
connection = oracledb.connect(user="system",password="oracle", dsn="localhost/xe")

cursor = connection.cursor()

iddept = input("Introdcuir un ID: ")
sql = f"select * from emp where dept_no = {iddept}"
cursor.execute(sql)

for row in cursor:
    print(f"Apellido: {row[1]} - Oficio: {row[2]} - Salario: {row[5]}")

cursor.close()
connection.close()
print("Fin del programa")


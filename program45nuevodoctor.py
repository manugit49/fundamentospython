import oracledb
print("Insertar nuevo doctor")
connection = oracledb.connect(user="system",password="oracle",dsn="localhost/xe")
cursor = connection.cursor()

#sql = "select max(doctor_no) + 1 as MAXIMO from doctor"
#cursor.execute(sql)
#row = cursor.fetchone()
#iddoctor = row[0]
#cursor.close()
#connection.cursor()
apellido = input("Apellido: ")
especialidad = input("Especialidad: ")
salario = int(input("Salario: "))
sql = "select HOSPITAL_COD, NOMBRE from hospital"
cursor.execute(sql)
for id, nombre in cursor:
    print(f"{id} - {nombre}")
print("Indique un código de hospital")
idhospital = int(input())
cursor.close()
cursor = connection.cursor()
sql = "insert into DOCTOR values (:idhospital, (select max(doctor_no) + 1 as MAXIMO from doctor), :ape, :espe, :sal)"
cursor.execute(sql, (idhospital, apellido, especialidad, salario,))
registros = cursor.rowcount
print(f"Registros afectados: {registros}")
connection.commit()
cursor.close()
connection.close()
print("Fin de programa")



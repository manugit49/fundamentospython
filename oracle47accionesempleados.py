import oracledb

class ConexionOracleEmpleados:
    def __init__(self):
        self.connection = oracledb.connect(user="system",password="oracle",dsn="localhost/xe")

    def updateSalarioEmpleado(self, id, salario):
        sql = "update EMP set salario = :salario where emp_no = :id"
        cursor = self.connection.cursor()
        cursor.execute(sql, (salario, id,))
        self.connection.commit()
        registros = cursor.rowcount
        cursor.close()
        return registros

    def deleteEmpleado(self, id):
        sql = "delete from EMP where emp_no = :id"
        cursor = self.connection.cursor()
        cursor.execute(sql, (id,))
        self.connection.commit()
        registros = cursor.rowcount
        cursor.close()
        return registros

    def updateSalarioEmpDeptno(self, id, salario):
        sql = "update EMP set salario = :salario where dept_no = :id"
        cursor = self.connection.cursor()
        cursor.execute(sql, (salario, id,))
        self.connection.commit()
        registros = cursor.rowcount
        cursor.close()
        return registros

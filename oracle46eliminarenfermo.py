import oracledb

class ConexionOracleEnfermos:
    def __init__(self):
        self.connection = oracledb.connect(user="system",password="oracle",dsn="localhost/xe")

    #Creamos método para eliminar enfermo y recibirá la inscrpción
    def eliminarEnfermo(self, inscripcion):
        sql = "delete from ENFERMO where INSCRIPCION=:dato"
        cursor = self.connection.cursor()
        cursor.execute(sql, (inscripcion, ))
        self.connection.commit()
        registros = cursor.rowcount
        cursor.close()
        return registros

    def modificarApellidoEnfermo(self, apellido, inscripcion):
        sql = "update ENFERMO set apellido = :ape where INSCRIPCION = :dato"
        cursor = self.connection.cursor()
        cursor.execute(sql, (apellido, inscripcion, ))
        self.connection.commit()
        registros = cursor.rowcount
        cursor.close()
        return registros
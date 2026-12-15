#Traemos el acceso a datos
from oracle46eliminarenfermo import ConexionOracleEnfermos
print("Probando clases de Oracle")
inscripcion = int(input("Inscripción del enfermo a eliminar: "))
#Debemos crear un objeto de Conexión
oracle = ConexionOracleEnfermos()
respuesta = oracle.eliminarEnfermo(inscripcion)
print(f"Enfermos eliminados: {respuesta}")
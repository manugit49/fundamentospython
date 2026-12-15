from oracle46eliminarenfermo import ConexionOracleEnfermos
print("Modificando enfermo")
inscripcion = input("Introduzca inscripción de enfermo: ")
apellido = input("Nuevo apellido del enfermo: ")
oracle = ConexionOracleEnfermos()
respuesta = oracle.modificarApellidoEnfermo(apellido, inscripcion)
print(f"Enfermos modificados: {respuesta}")
print("Fin de programa")
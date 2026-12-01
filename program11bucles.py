print("Ejemplo de bucles")

# bucle for
for i in range(10):
    print(f"for: {i}")# normalmente empieza en 0 y termina en 9
# indicar en for, inicio y final -1
for i in range(2, 10): # aqui seria 10-1 el final y empezaria la cuenta en 2
    print(f"for: {i}")
print("------------------------------")

# necesitamos una variable para finalizar el bucle
contador = 1
while (contador <= 10):
    print(f"Contador: {contador}")
    contador += 1
print("Fin del programa")
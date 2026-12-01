print("Mayor 3 numeros")
print("Dame numero 1: ")
num1 = int(input())
print("Dame numero 2: ")
num2 = int(input())
print("Dame numero 3: ")
num3 = int(input())
suma = num1 + num2 + num3
media = suma / 3
mayor = 0

if (num1 > num2 and num1 > num3):
    mayor = num1
elif (num2 > num1 and num2 > num3):
    mayor = num2
else:
    mayor = num3

print(f"El número mayor es el {mayor}")
print(f"La suma de los tres número es {suma}")
print(f"La media de los tres es {media:.2f}")
print("Fin del programa")

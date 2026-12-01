print("Clase string")
texto = "primer python"
#Vamos a probar diferentes métodosy ver qué hacen
print(f"upper(): {texto.upper()}")#función
print(f"función len(): {len(texto)}")#método
print(f"replace(o, @): {texto.replace("o","@")}")
print(f"Letra posición 12: {texto[12]}")
print(f"find(py): {texto.find('py')}")
print(f"find(w): {texto.find('w')}")
print(f"rfind(x): {texto.rfind('x')}") 
print(f"startswith(A): {texto.startswith('A')}")
print(f"endswith(on): {texto.endswith('on')}")
print(f"isdigit(): {texto.isdigit()}")
print(f"isalpha(): {texto.isalpha()}")
print(f"isalnum(): {texto.isalnum()}")
print(f"count(i): {texto.count('i')}")
#Vamos a visualizar como funciona substring
substring = texto[2:5]
print(f"texto[2:5]: {substring}")
#podemos recorrer letra a letra los elementos de la palabra
#posicion 0 a len() - 1
longitud = len(texto)
for i in range(longitud):
    letra = texto[i]
    print(f"letra[{i}]: {letra}")
#podemos averiguar si lo que nos ha dado un usuario 
#son numeros (por ejemplo)
aux = input("Dame numero: ")
if (aux.isdigit()):
    print(f"Has introducido numeros, adelante!!! {aux}")
else:
    print(f"No has introducido numeros!!! {aux}")
print("Fin el programa")
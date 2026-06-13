# ===============================================================================
# EJERCICIO: Buscar un número y mostrar sus posiciones
# ===============================================================================
print("\033c")

edades = (23, 24, 18, 20, 23, 24, 19, 24)

# Forma 1
numero = int(input("Dame el número a buscar: ").strip())
posiciones_lista = []

for i in range(0, len(edades)):
    if edades[i] == numero:
        posiciones_lista.append(i)

posiciones_tupla1 = tuple(posiciones_lista)

for i in posiciones_tupla1:
    print(f"El número {numero} se encontró en la posición: {i}")


# Forma 2
numero = int(input("Dame el número a buscar: ").strip())
posiciones_set = set()  
posiciones_set.clear()  

for i in range(0, len(edades)):
    if edades[i] == numero:
        posiciones_set.add(i)

posiciones_tupla2 = tuple(posiciones_set)

for i in posiciones_tupla2:
    print(f"El número {numero} se encontró en la posición: {i}")
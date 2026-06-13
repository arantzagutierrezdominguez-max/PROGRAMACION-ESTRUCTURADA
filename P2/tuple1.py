
# ===============================================================================
# EJEMPLO 1: Creación y recorrido de Tuplas con ciclo FOR, FOR IN RANGE y WHILE
# ===============================================================================
print("\033c")  

paises1 = ('Mexico', 'Canada', 'EUA')
varios = ('Hola', True, 33, 3.1416)

print(paises1)
print(varios)


for i in paises1:
    print(i)


for i in range(0, len(paises1)):
    print(paises1[i])


i = 0
while i < len(paises1):
    print(paises1[i])
    i += 1

print(f"\nEl país que inaugura la copa del mundo 2026 es: {paises1[0]}")

#RETOS 1
'''
Crear un programa que calcule e imprima cualquier tabla de multiplicar

Restricciones: 
1.- Con estructuras de control
2.- Sin funciones
'''

print("\033c")

num_tabla = int(input("Dame un numero para obtener la tabla de multiplicar: "))

for num in range(1, 11):
    multi = num_tabla * num
    print(f"{num_tabla} X {num} = {multi}")
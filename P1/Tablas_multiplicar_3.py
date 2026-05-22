#RETO 2
'''
  Crear un programa que calcule e imprima cualquier tabla de multiplicar

  Restricciones: 
  1.- Con estructuras de control con for con decrementos de 10
  2.- Sin funciones

'''
print("\033c")
num_tabla=int(input("Dame un numero para obtener la tabla de multiplicar: "))
num=1
for i in range (100,0,-10): 
  multi=num_tabla*num
  print(f"{num_tabla} X {num} = {multi}")
  num+=1
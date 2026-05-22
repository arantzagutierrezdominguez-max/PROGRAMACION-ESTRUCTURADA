#RETO 4 / DIFERENTE LOGICA

'''
  Crear un programa que calcule e imprima cualquier tabla de multiplicar

  Restricciones: 
  1.- Sin estructuras de control
  2.- Con funciones

'''

print("\033c")

def tabla(num_tab,n):
  mul=num_tab*n
  print(f"{num_tab} X {n} = {mul}")
  n+=1
  return n

num_tabla=int(input ("Dame un numero para obtener la tabla de multiplicar: "))

num=1

num=tabla(num_tabla,num)
num=tabla(num_tabla,num)
num=tabla(num_tabla,num)
num=tabla(num_tabla,num)
num=tabla(num_tabla,num)
num=tabla(num_tabla,num)
num=tabla(num_tabla,num)
num=tabla(num_tabla,num)
num=tabla(num_tabla,num)
num=tabla(num_tabla,num)
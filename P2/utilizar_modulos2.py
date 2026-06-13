# ==========================================
# 2da forma de utilizar módulos (La mejor práctica)
# ==========================================
from modulos import borrarPantalla, funcion1, funcion4

borrarPantalla()
funcion1()

nom = "Daniel"
ape = "Carreón" 

name, lastname = funcion4(nom, ape)
print(f"Nombre: {name}\nApellidos:{lastname}")
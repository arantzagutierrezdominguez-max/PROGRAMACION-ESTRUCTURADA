# ==========================================
# ARCHIVO: modulos.py
# ==========================================

# --- Función tipo #1: No recibe parámetros, no regresa valor ---
def borrarPantalla():
    print("\033c")

# --- Función tipo #1: No recibe parámetros, no regresa valor ---
def funcion1():
    nombre = input("Nombre: ").upper().strip()
    apellidos = input("Apellidos: ").upper().strip()
    print(f"El nombre del alumno es: {nombre} {apellidos}")

# --- Función tipo #2: No recibe parámetros, SÍ regresa valor ---
def funcion2():
    nombre = input("Nombre: ").upper().strip()
    apellidos = input("Apellidos: ").upper().strip()
    return nombre, apellidos

# --- Función tipo #3: SÍ recibe parámetros, no regresa valor ---
def funcion3(nom, ape):
    print(f"El nombre del alumno es: {nom} {ape}")

# --- Función tipo #4: SÍ recibe parámetros, SÍ regresa valor ---
def funcion4(nom, ape):
    return nom, ape


borrarPantalla()
funcion1()
funcion3("Daniel", "Carreón")
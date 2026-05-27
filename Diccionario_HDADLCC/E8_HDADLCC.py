# Diccionario en python
# Hector De La Cruz

# Importamos la libreria 
import pyfiglet
# Creamos una variable titulo que almacene lo que vamos a mostrar en pantalla 
Titulo = pyfiglet.figlet_format("HectorDeLacruz")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTGREEN_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

# Creamos el diccionario
def registro_empleados(): 

    empleados = {}

    cantidad = int(input("⁉️👪¿Cuantos empleados desea registrar? "))
    # Iniciamos un bucle que se repetirá la cantidad de veces que indicó el usuario
    for i in range(cantidad):
        print(f"\nRegistro del empleado #{i + 1}") # Mostramos el numero del empleado

        nombre = input("🧑Ingrese el nombre del empleado: ")

        cargo = input("👨‍🏭Ingrese el cargo del empleado: ")

        empleados[nombre] = cargo

    # Mostramos el Listado completo de empleados con sus cargos
    print("\n@ Listado de Empleados Registrados:")
    for nombre, cargo in empleados.items(): # Recorremos cada par clave-valor del diccionario
        print(f"- {nombre}: {cargo}") # Mostramos el nombre del empleado y su cargo

#Llamamos a la función para ejecutar el programa
registro_empleados()
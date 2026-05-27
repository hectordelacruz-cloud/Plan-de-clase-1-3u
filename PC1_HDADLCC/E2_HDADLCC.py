# Tuplas en Python 
# Hector De La Cruz

# Importamos la libreria
import pyfiglet
Titulo = pyfiglet.figlet_format("HectorDeLaCruz")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTGREEN_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

# Creamos una tupla de Tuplas, cada una con nombre y precio de producto 
Productos = (("Laptop", 6500), ("Monitor", 1800), ("Teclado", 250), ("Mouse", 120), ("Iphone", 2220), ("Play 5", 650), ("Smartwatch", 4290), ("Camara", 7650))

# Mostramos titulo del listado
print("Lista de productos tecnologicos disponibles: ")

# Recorremos la tupla principal con un ciclo
for Producto, Precio in Productos:
    # Imprimimos cada producto con su precio 
    print(f"- {Producto}: Q{Precio}")
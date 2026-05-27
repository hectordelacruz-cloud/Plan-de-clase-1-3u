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
def inventario_productos():

    inventario = {}
    cantidad = int(input("¿Cuántos productos tecnológicos desea registrar? "))

    for i in range(cantidad):
        print(f"\nRegistro del producto #{i + 1}") # Mostramos el número del producto a registrar
        # Solicitamos el nombre del producto
        nombre = input("📋Ingrese el nombre del producto: ")
        # Solicitamos la cantidad en stock
        stock = int(input("🧮Ingrese la cantidad disponible: "))
        # Solicitamos el precio del producto
        precio = float(input("💵Ingrese el precio por unidad (Q) : "))
        # Guardamos la información del producto como un diccionario anidado
        inventario[nombre] = {"stock": stock, "precio": precio}
    # Mostramos el inventario completo
    print("\n Inventario de productos tecnologicos:")
    for producto, datos in inventario.items(): # Recorremos el diccionario
        # 'producto' es la clave, 'datos' es un subdiccionario con stock y precio
        print(f"- {producto}: {datos['stock']} unidades disponibles, Q{datos['precio' ] : . 2f} cada una")

#Llamamos a la función para ejecutar el programa
inventario_productos()
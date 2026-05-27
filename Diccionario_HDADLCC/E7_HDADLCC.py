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
carrito_compra = {}
continuar = True
while continuar:
    item = input('🎨Introduce un articulo: ')
    precio = float(input('🤑Introduce el precio de ' + item + ': ') )
    carrito_compra[item] = precio
    continuar = input('⁉️¿Quieres añadir artículos a la lista (Si/No)? ') == "Si"
coste = 0
print('Lista de la compra')
for item, precio in carrito_compra.items():
    print(item, '\t', precio)
    coste += precio
print('Coste total: ', coste)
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
monedas = {'💵 Euro' : '€' , 'Dollar' : '$' , 'Yen' : '¥'}
moneda = input("🫰 Introduce una divisa: ")
if moneda.title() in monedas:
    print(monedas[moneda.title()])
else:
    print("La divisa no está.")
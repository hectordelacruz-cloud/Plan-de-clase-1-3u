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
frutas = {'Plátano': 1.35, 'Manzana' : 0.8, 'Pera' :0.85, 'Naranja' : 0.7}
fruta = input('🍉¿Que fruta quieres? ') . title()
kg = float(input('🍒¿Cuantos kilos? '))
if fruta in frutas:
    print(kg, 'kilos de', fruta, 'valen Q.', frutas[fruta]*kg)
else:
    print("Lo siento, la fruta", fruta, "no está disponible.")
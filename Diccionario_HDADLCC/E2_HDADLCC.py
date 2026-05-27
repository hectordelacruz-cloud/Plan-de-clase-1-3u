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
nombre = input('👦¿Como te llamas? ')
edad = input('🙃¿Cuantos anos tienes? ')
direccion = input('🏠¿Cual es tu direccion? ')
telefono = input('🤳¿Cual es tu nūmero de teléfono? ')
clave = input('💯¿Cual es tu numero de clave? ')

persona = {'nombre': nombre, 'edad': edad, 'direccion': direccion, 'telefono': telefono, 'clave': clave}
print(persona['nombre'], 'tiene', persona['edad'], 'anos, vive en', persona['direccion'], 'y su numero de telefono es', persona['telefono'], 'y su numero de clave es', persona['clave'])
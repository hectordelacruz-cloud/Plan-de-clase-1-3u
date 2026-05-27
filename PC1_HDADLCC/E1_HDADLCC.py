# Tuplas en Python 
# Hector De La Cruz

# Importamos la libreria
import pyfiglet
Titulo = pyfiglet.figlet_format("HectorDeLaCruz")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTGREEN_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)


# Creamos una tupla con los nombres de empleados autorizados
Empleados_Autorizados = ("Hector", "Cesar", "Byron", "Cuc", "Diego", "Mark", "Cuñado", "Angel", "Canche", "Marlon" )

# Mensaje de bienvenida al sistema 
print("✅ Verificacion de acceso al sistema ")

# Solicitamos el nombre del usuario 
Nombre = input("Ingrese su nombre: ")

# Verificamos si el nombre esta dentro de la tupla 
if Nombre in Empleados_Autorizados:

    print(f"Acceso concedido a {Nombre} ✅")
else:
    # Si no esta, denegamos acceso 
    print("Acceso denegado. Usuario no autorizado. ❌")
# Tuplas en Python 
# Hector De La Cruz

# Importamos la libreria
import pyfiglet
Titulo = pyfiglet.figlet_format("HectorDeLaCruz")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTGREEN_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

# Definimos tuplas con los nombres de empleados presentes por dia 
Lunes = ("Hector", "Byron", "Marlon")
Martes = ("Hector", "Marlon", "Byron")
Miercoles = ("Mark", "Byron", "Cuc")
Jueves = ("Hector", "Cuc", "Mark")
Viernes = ("Byron", "Cuc", "Marlon")
# Solicitamos al usuario el nombre del empleado a revisar 
Nombre = input("Ingrese el nombre del empleado para revisar su asistencia: ")
# Inicializamos el contador de dias presente 
Presente = 0
# Verificamos si el empleado estuvo presente cada dia 
if Nombre in Lunes:
    Presente += 1
if Nombre in Martes:
    Presente += 1
if Nombre in Miercoles:
    Presente += 1
if Nombre in Jueves:
    Presente += 1
if Nombre in Viernes:
    Presente += 1
# Mostramos cuantos dias asistio el empleado 
print(f"{Nombre} Asistio {Presente} dias esta semana")
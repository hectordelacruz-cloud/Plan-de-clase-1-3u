# Tuplas en Python 
# Hector De La Cruz

# Importamos la libreria
import pyfiglet
Titulo = pyfiglet.figlet_format("HectorDeLaCruz")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTGREEN_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

# Tupla que contiene los salarios de los empleados
Salarios = (6000, 6500, 4800, 7100, 5800)

# Inisializamos la suma total - DJDLA
Total = 0

# Recorremos la tupla y sumamos cada salario
for Salario in Salarios:
    Total += Salario

# Mostramos el total acumulado
print("Total de salarios a apagar este mes: Q", Total)
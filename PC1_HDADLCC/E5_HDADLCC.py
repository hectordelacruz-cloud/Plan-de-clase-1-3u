# Tuplas en Python 
# Hector De La Cruz

# Importamos la libreria
import pyfiglet
Titulo = pyfiglet.figlet_format("HectorDeLaCruz")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTGREEN_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

# Tupla que contiene las opciones del menu como pares
Menu_Soporte = (
    ("1", "Ver tickets abiertos 📂"),
    ("2", "Registrar nuevo ticket 📄"),
    ("3", "Cerrar ticket 🔒"),
    ("4", "Salir del sistema 👋")
)
print("🛠️ Menú de soporte técnico ")

# Mostramos cada opcion usando un ciclo
for Codigo, Descripcion in Menu_Soporte:
    print(f"{Codigo}, {Descripcion}")

# Iniciamos un bucle para que el usuario interactue
while True:
    # Solicitamos una opcion
    Opcion = input("Seleccione una opcion (1-4): ")

    # Evaluamos cada opcion usando condicionales
    if Opcion == "1":
        print(" 📁 Mostrando tickets abiertos")
    elif Opcion == "2":
        print("💾 Inciando registro de nuevo ticket")
    elif Opcion == "3":
        print("✅ Ticket cerrado correctamente.")
    elif Opcion == "4":
        print("Saliendo del sistema, Gracias")
        break 
    else:
        print("❌ Opcion invalida. Intentelo de nuevo")
# DFMDP
# Tuplas en Python 
import pyfiglet
from colorama import init, Fore, Back, Style
from rich.console import Console
init()
titulo = pyfiglet.figlet_format("Daniel")
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.GREEN + "Texto en color green")
# Definimos tuplas con los nombres de empleados presentes por día
lunes = ("Ana", "Luis", "Carlos")
martes = ("Ana", "Sofia", "Luis")
miercoles = ("Carlos", "Luis", "Marta")
jueves = ("Ana", "Carlos", "Sofia")
viernes = ("Luis", "Marta", "Sofia")
# Solicitamos al usuario el nombre del empleado a revisar
nombre = input("\n🧑 Ingrese el nombre del empleado para revisar su asistencia: ")
# Inicializamos el contador de días presente
presente = 0
# Verificamos si el empleado estuvo presente cada día
if nombre in lunes:
    presente += 1
if nombre in martes:
    presente += 1
if nombre in miercoles:
    presente += 1
if nombre in jueves:
    presente += 1
if nombre in viernes:
    presente += 1
# Mostramos cuántos días asistió el empleado
print(f"\n📅 El empleado {nombre} asistió {presente} días.")
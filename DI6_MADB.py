#                           Ejercicio No#6
#                                 MADB
# Colocamos nombre con el color deseado
import pyfiglet
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("Alexander")
init()
print(Fore.GREEN + titulo + Style.RESET_ALL)
print(Fore.RED)

# Diccionario para guardar los datos de la persona
persona = {}
# Variable para controlar el ciclo
continuar = True
# Ciclo que permite ingresar datos mientras el usuario quiera
while continuar:
    # Solicita el nombre del dato
    clave = input('🧾que dato quieres introducir: ')
    # Solicita el valor del dato
    valor = input(clave + ': ')
    # Guarda el dato y su valor en el diccionario
    persona[clave] = valor
    # Muestra el diccionario actualizado
    print(persona)
    # Pregunta si desea agregar más información
    continuar = input('🧾💻quieres añadir mas informacion si / no ') == "si"

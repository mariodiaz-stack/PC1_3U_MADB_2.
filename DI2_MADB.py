#                           Ejercicio No#2
#                                 MADB
# Colocamos nombre con el color deseado
import pyfiglet
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("Alexander")
init()
print(Fore.GREEN + titulo + Style.RESET_ALL)
print(Fore.RED)

# Guardara las bariales monedas en el diccionario
monedas = {'Euro':'€', 'Dollar':'$','Yen':'¥','Quetzal':'Q'}
moneda = input(" 🧾Introduce una division: ")
# Utilizaremos un if para mandar ver si esta o no las bariales
if moneda.title() in monedas:
    print(monedas[moneda.title()])
else:
    print("❎ La division no esta ")
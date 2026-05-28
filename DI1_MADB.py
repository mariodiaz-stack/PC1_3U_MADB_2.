#                           Ejercicio No#1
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
# Mensaje de erro al no estar la variable o divicion
print(monedas.get(moneda.title(), "❎la divicion no esta."))
#                           Ejercicio No#4
#                                 MADB
# Colocamos nombre con el color deseado
import pyfiglet
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("Alexander")
init()
print(Fore.GREEN + titulo + Style.RESET_ALL)
print(Fore.RED)

# Guardara las bariales monedas en el diccionario
frutas = {'🍌Platano':1.35, '🍎Manzana':0.8,'🍐Pera':0.85,'🍊Naranja':0.7}
# Mensaje para que el usuario elija y cuanto quiere
fruta = input(' 🧾Que fruta quieres: ').title()
kg = float(input('💻Cuantos kilos quieres '))
# Utilizaremos un if para mandar ver si esta o no las bariales
if fruta in frutas:
    print(kg, 'kilo de', fruta, 'valen Q.', frutas[fruta]* kg)
else:
    print(" Lo siento la futra", fruta, " No esta disponible")
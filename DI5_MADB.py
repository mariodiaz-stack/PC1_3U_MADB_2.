#                           Ejercicio No#5
#                                 MADB
# Colocamos nombre con el color deseado
import pyfiglet
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("Alexander")
init()
print(Fore.GREEN + titulo + Style.RESET_ALL)
print(Fore.RED)
# Diccionario que mapea el número del mes con su
# nombre correspondiente.
meses = {1: 'Enero', 2: 'Febrero', 3:'Marzo',4:'Abril',5:'Mayo',
               6:'Junio',7:'Julio',8:'Agosto',9:'Septiembre',10: 'Octubre',
               11:'Nobiembre',12:'Diciembre'}
# Solicita al usuario que ingrese una fecha desde la terminal.
fecha = input('📅Introduce una fecha en formato dd/mm/aa: ')
# Divide la cadena de texto en una lista utilizando la barra '/'
# como separador.Si el usuario introduce "27/05/2026",
# fecha se convierte en ['27', '05', '2026']
fecha = fecha.split('/')
# Imprime el resultado final accediendo a las posiciones de
# la lista y al diccionario.
print(fecha[0], 'de' ,meses[int(fecha[1])], 'de', fecha[2] )
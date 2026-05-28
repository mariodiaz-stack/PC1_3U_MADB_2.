#                           Ejercicio No#3
#                                 MADB
# Colocamos nombre con el color deseado
import pyfiglet
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("Alexander")
init()
print(Fore.GREEN + titulo + Style.RESET_ALL)
print(Fore.RED)

# Captura de datos del usuario todas las entradas se guardan como cadenas
# de texto
nombre = input('🧾¿Cómo te llamas? ')
edad = input('🧾¿Cuántos años tienes? ')
direccion = input('🧾¿Cuál es tu dirección? ')
telefono = input('🧾¿Cuál es tu número de teléfono? ')

# Creación del diccionario
# Se crea una estructura de datos clave valor llamada 'persona'
# Las claves son los textos a la izquierda y los valores son las
# variables anteriores.
persona = {'nombre': nombre,'edad': edad,'direccion': direccion,'telefono':
    telefono }

# Impresión y formateo de los resultados
# Se accede a los datos almacenados en el diccionario usando sus llaves
# y se concatenan con texto explicativo para formar una frase completa.
print(persona['nombre'], 'tiene', persona['edad'], 'años, vive en', persona['direccion'],
    'y su número de teléfono es', persona['telefono'])
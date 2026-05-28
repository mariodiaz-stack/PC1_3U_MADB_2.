#                           Ejercicio No#7
#                                 MADB
# Colocamos nombre con el color deseado
import pyfiglet
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("Alexander")
init()
print(Fore.GREEN + titulo + Style.RESET_ALL)
print(Fore.RED)

# Diccionario con los cursos y sus créditos
curso = {'📚Matemáticas': 6, '📚Física': 4, '📚Química': 5}

#  Variable para almacenar el total de créditos
total_creditos = 0

# Recorre cada curso y sus créditos
for asignaruta, creditos in curso.items():
    #  Muestra el nombre del curso y sus créditos
    print(asignaruta, 'tiene', creditos, 'créditos 📖')

    # ➕ Suma los créditos al total
    total_creditos += creditos

#  Muestra el total de créditos del curso
print("🎓 Número total de créditos del curso:", total_creditos)
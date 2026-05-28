#                           Ejercicio No#8
#                                 MADB
# Colocamos nombre con el color deseado
import pyfiglet
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("Alexander")
init()
print(Fore.GREEN + titulo + Style.RESET_ALL)
print(Fore.RED)

# Diccionario para guardar los artículos y precios
carrito_compra = {}
#  Variable para controlar el ciclo
continuar = True
#  Ciclo para agregar artículos al carrito
while continuar:
    #  Solicita el nombre del artículo
    item = input('🛍️ Introduce un artículo: ')
    #  Solicita el precio del artículo
    precio = float(input('💵 Introduce el precio de ' + item + ': '))
    #  Guarda el artículo y su precio
    carrito_compra[item] = precio
    #  Pregunta si desea agregar más artículos
    continuar = input('➕ ¿Quieres añadir artículos a la lista (Si/No)? ') == "Si"
#  Variable para guardar el costo total
coste = 0
#  Muestra la lista de compras
print('🛒 Lista de la compra')
#  Recorre los artículos y precios
for item, precio in carrito_compra.items():
    # 🧾 Muestra cada artículo con su precio
    print(item, '\t', precio)
    # ➕ Suma el precio al costo total
    coste += precio
# 💰 Muestra el costo total
print('💲 Coste total:', coste)
#                           Ejercicio No#2
#                                 MADB
# Colocamos nombre con el color deseado
import pyfiglet
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("Alexander")
init()
print(Fore.GREEN + titulo + Style.RESET_ALL)
print(Fore.RED)

# Este programa permite gestionar un inventario de productos
# almacenando el nombre, cantidad y precio de cada producto.
# Definimos una función para organizar el código
def inventario_productos():
    # Creamos un diccionario vacío para guardar los productos
    inventario = {}
    #Solicitamos cuántos productos desea registrar el usuario
    cantidad = int(input("🛒 ¿Cuántos productos tecnológicos desea registrar? "))
    # Bucle para registrar los datos de cada producto
    for i in range(cantidad):
        # Mostramos el número del producto
        print(f"\n📦 Registro del producto #{i + 1}")
        #Solicitamos el nombre del producto
        nombre = input("🖥️ Ingrese el nombre del producto: ")
        # Solicitamos la cantidad disponible
        stock = int(input("📊 Ingrese la cantidad disponible: "))
        # Solicitamos el precio del producto
        precio = float(input("💰 Ingrese el precio por unidad (Q): "))
        # Guardamos la información en un diccionario anidado
        inventario[nombre] = {
            "stock": stock,
            "precio": precio
        }
    # Mostramos el inventario completo
    print("\n📑 Inventario de productos tecnológicos:")
    # Recorremos el diccionario
    for producto, datos in inventario.items():
        # Mostramos el nombre, stock y precio del producto
        print(f"🛍️ {producto}: {datos['stock']} unidades disponibles, Q{datos['precio']:.2f} cada una")
# Llamamos a la función para ejecutar el programa
inventario_productos()
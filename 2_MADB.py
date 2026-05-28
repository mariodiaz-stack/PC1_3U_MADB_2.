#                           Ejercicio No#1
#                                 MADB
# Colocamos nombre con el color deseado
import pyfiglet
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("Alexander")
init()
print(Fore.GREEN + titulo + Style.RESET_ALL)
print(Fore.RED)

#  Este programa permite registrar nombres de empleados
# junto con sus cargos utilizando un diccionario en Python
# y mostrando la lista final de empleados registrados.
# Se define una función llamada 'registro_empleados'
def registro_empleados():
    #  Creamos un diccionario vacío para guardar los datos de los empleados
    empleados = {}
    # Solicitamos al usuario cuántos empleados desea registrar
    cantidad = int(input("👥 ¿Cuántos empleados desea registrar? "))
    #  Iniciamos un bucle que se repetirá la cantidad de veces indicada
    for i in range(cantidad):
        #  Mostramos el número del empleado
        print(f"\n🧾 Registro del empleado #{i + 1}")
        #  Solicitamos el nombre del empleado
        nombre = input("✏️ Ingrese el nombre del empleado: ")
        #  Solicitamos el cargo del empleado
        cargo = input("🏢 Ingrese el cargo del empleado: ")
        #  Guardamos el nombre como clave y el cargo como valor
        empleados[nombre] = cargo
    #  Mostramos el listado completo de empleados registrados
    print("\n📑 Listado de Empleados Registrados:")
    #  Recorremos cada par clave-valor del diccionario
    for nombre, cargo in empleados.items():
        # ️ Mostramos el nombre y cargo de cada empleado
        print(f"👤 {nombre}: {cargo}")
# ▶ Llamamos a la función para ejecutar el programa
registro_empleados()
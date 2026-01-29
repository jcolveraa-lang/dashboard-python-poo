import os
import subprocess

def mostrar_codigo(ruta_script):
    # Convierte la ruta en absoluta
    ruta_script_absoluta = os.path.abspath(ruta_script)
    try:
        with open(ruta_script_absoluta, 'r', encoding='utf-8') as archivo:
            codigo = archivo.read()
            print(f"\n--- Código del archivo: {ruta_script} ---\n")
            print(codigo)
            return codigo
    except FileNotFoundError:
        print("❌ El archivo no se encontró.")
        return None
    except Exception as e:
        print(f"❌ Error al leer el archivo: {e}")
        return None

def ejecutar_codigo(ruta_script):
    try:
        if os.name == 'nt':  # Windows
            subprocess.Popen(['cmd', '/k', 'python', ruta_script])
        else:  # Linux / Mac
            subprocess.Popen(['xterm', '-hold', '-e', 'python3', ruta_script])
    except Exception as e:
        print(f"❌ Error al ejecutar el script: {e}")

def mostrar_menu():
    ruta_base = os.path.dirname(_file_)

    modulos = {
        '1': 'Unidad 1',
        '2': 'Unidad 2',
        '3': 'Acerca del sistema'
    }

    while True:
        print("\n===================================")
        print(" Menú Principal - Sistema POO ")
        print("===================================")

        for key in modulos:
            print(f"{key} - {modulos[key]}")
        print("0 - Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == '0':
            print("👋 Gracias por usar el sistema.")
            break
        elif opcion == '3':
            mostrar_acerca()
        elif opcion in ['1', '2']:
            mostrar_sub_menu(os.path.join(ruta_base, modulos[opcion]))
        else:
            print("⚠️ Opción no válida, intente nuevamente.")

def mostrar_acerca():
    print("\n📘 Acerca del sistema")
    print("----------------------------")
    print("Proyecto: Dashboard de Programación Orientada a Objetos")
    print("Estudiante: Jesica")
    print("Materia: Programación Orientada a Objetos")
    print("Institución: Universidad")
    input("\nPresiona Enter para regresar al menú principal...")

def mostrar_sub_menu(ruta_unidad):
    sub_carpetas = [f.name for f in os.scandir(ruta_unidad) if f.is_dir()]

    while True:
        print("\n📂 Submenú - Seleccione un tema")
        for i, carpeta in enumerate(sub_carpetas, start=1):
            print(f"{i} - {carpeta}")
        print("0 - Regresar al menú principal")

        opcion = input("Seleccione una opción: ")

        if opcion == '0':
            break
        else:
            try:
                indice = int(opcion) - 1
                if 0 <= indice < len(sub_carpetas):
                    mostrar_scripts(os.path.join(ruta_unidad, sub_carpetas[indice]))
                else:
                    print("⚠️ Opción fuera de rango.")
            except ValueError:
                print("⚠️ Ingrese un número válido.")

def mostrar_scripts(ruta_sub_carpeta):
    scripts = [f.name for f in os.scandir(ruta_sub_carpeta)
               if f.is_file() and f.name.endswith('.py')]

    while True:
        print("\n📄 Scripts disponibles")
        for i, script in enumerate(scripts, start=1):
            print(f"{i} - {script}")
        print("0 - Regresar")
        print("9 - Menú principal")

        opcion = input("Seleccione una opción: ")

        if opcion == '0':
            break
        elif opcion == '9':
            return
        else:
            try:
                indice = int(opcion) - 1
                if 0 <= indice < len(scripts):
                    ruta_script = os.path.join(ruta_sub_carpeta, scripts[indice])
                    codigo = mostrar_codigo(ruta_script)
                    if codigo:
                        ejecutar = input("¿Desea ejecutar el script? (1 = Sí / 0 = No): ")
                        if ejecutar == '1':
                            ejecutar_codigo(ruta_script)
                        input("\nPresiona Enter para continuar...")
                else:
                    print("⚠️ Opción inválida.")
            except ValueError:
                print("⚠️ Ingrese un número válido.")

# Programa principal
if __name__ == "_main_":
    mostrar_menu()

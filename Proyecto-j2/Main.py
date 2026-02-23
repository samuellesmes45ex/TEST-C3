from usuarios import gestionar_usuarios
from Herramientas import gestionar_herramientas, listar_herramientas
from prestamos import gestionar_prestamos, solicitar_prestamo
from reportes import menu_reportes

def menu_principal():
    while True:
        print("\n===== Bienvenidos =====")
        print("1. Ingresar como administrador")
        print("2. Ingresar como usuario")
        print("3. Salir")

        try:
            opcion = int(input("Seleccione una opción: "))
        except ValueError:
            print("Opción inválida")
            continue

        if opcion == 1:
            usuario_actual = "administrador"
            menu_admin(usuario_actual)

        elif opcion == 2:
            usuario_actual = "usuario"
            menu_usuario(usuario_actual)

        elif opcion == 3:
            print("Saliendo del sistema...")
            break

        else:
            print("Opción fuera de rango")


def menu_admin(usuario_actual):
    while True:
        print("\n--- Menu Administrador ---")
        print("1. Gestionar usuarios")
        print("2. Gestionar herramientas")
        print("3. Gestionar préstamos")
        print("4. Consultas y reportes")
        print("5. Salir del programa...")

        try:
            opcion = int(input("Seleccione una opción: "))
        except ValueError:
            print("Opción inválida")
            continue

        if opcion == 1:
            gestionar_usuarios(usuario_actual)

        elif opcion == 2:
            gestionar_herramientas(usuario_actual)

        elif opcion == 3:
            gestionar_prestamos(usuario_actual)

        elif opcion == 4:
            menu_reportes()

        elif opcion == 5:
            break

        else:
            print("Opción fuera de rango")


def menu_usuario(usuario_actual):
    while True:
        print("\n--- Menu Usuario ---")
        print("1. Consultar herramientas")
        print("2. Solicitar préstamo")
        print("3. Volver al menú principal")

        try:
            opcion = int(input("Seleccione una opción: "))
        except ValueError:
            print("Opción inválida")
            continue

        if opcion == 1:
            from Herramientas import listar_herramientas
            listar_herramientas()

        elif opcion == 2:
            from prestamos import solicitar_prestamo
            solicitar_prestamo(usuario_actual)

        elif opcion == 3:
            break

        else:
            print("Opción fuera de rango")


if __name__ == "__main__":
    menu_principal()






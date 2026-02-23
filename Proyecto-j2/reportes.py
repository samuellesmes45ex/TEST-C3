from Herramientas import cargar_herramientas
from prestamos import cargar_prestamos
from usuarios import cargar_usuarios


def menu_reportes():
    while True:
        print("\n--- Consultas y Reportes ---")
        print("1. Herramientas con stock bajo")
        print("2. Préstamos activos")
        print("3. Historial de préstamos por usuario")
        print("4. Herramientas más solicitadas")
        print("5. Usuarios que más solicitan")
        print("6. Volver")

        try:
            opcion = int(input("Seleccione una opción: "))
        except ValueError:
            print("Opción inválida")
            continue

        if opcion == 1:
            herramientas_stock_bajo()
        elif opcion == 2:
            prestamos_activos()
        elif opcion == 3:
            historial_prestamos_usuario()
        elif opcion == 4:
            herramientas_mas_solicitadas()
        elif opcion == 5:
            usuarios_mas_solicitan()
        elif opcion == 6:
            break
        else:
            print("Opción fuera de rango")


def herramientas_stock_bajo():
    herramientas = cargar_herramientas()

    print("\n--- Herramientas Con Stock Bajo ---")
    for h in herramientas:
        if h["cantidad"] < 3:
            print(f"ID: {h['id']} | {h['nombre']} | Cantidad: {h['cantidad']}")


def prestamos_activos():
    prestamos = cargar_prestamos()

    print("\n--- Prestamos activos ---")
    for p in prestamos:
        if p["estado"] == "activo":
            print(
                f"Préstamo ID: {p['id']} | "
                f"Usuario ID: {p['id_usuario']} | "
                f"Herramienta ID: {p['id_herramienta']} | "
                f"Cantidad: {p['cantidad']}"
            )


def historial_prestamos_usuario():
    prestamos = cargar_prestamos()

    try:
        id_usuario = int(input("Ingrese ID del usuario: "))
    except ValueError:
        print("ID inválido")
        return

    print("\n--- Historial de Prestamos ---")
    for p in prestamos:
        if p["id_usuario"] == id_usuario:
            print(
                f"Préstamo ID: {p['id']} | "
                f"Herramienta ID: {p['id_herramienta']} | "
                f"Estado: {p['estado']}"
            )


def herramientas_mas_solicitadas():
    prestamos = cargar_prestamos()
    conteo = {}

    for p in prestamos:
        id_herramienta = p["id_herramienta"]

        if id_herramienta in conteo:
            conteo[id_herramienta] = conteo[id_herramienta] + 1
        else:
            conteo[id_herramienta] = 1

    print("\n--- Herramientas Mas Solicitadas ---")
    for id_h, cantidad in conteo.items():
        print(f"Herramienta ID {id_h}: {cantidad} préstamos")


def usuarios_mas_solicitan():
    prestamos = cargar_prestamos()
    conteo = {}

    for p in prestamos:
        id_usuario = p["id_usuario"]

        if id_usuario in conteo:
            conteo[id_usuario] = conteo[id_usuario] + 1
        else:
            conteo[id_usuario] = 1

    print("\n--- Usuarios Que Mas Solicitan ---")
    for id_u, cantidad in conteo.items():
        print(f"Usuario ID {id_u}: {cantidad} préstamos")
import json
import os


from usuarios import cargar_usuarios
from Herramientas import cargar_herramientas, guardar_herramientas


Archivo_prestamos = "prestamos.json"



def cargar_prestamos():
    if not os.path.exists(Archivo_prestamos):
        return[]
    

    with open (Archivo_prestamos, "r", encoding="utf-8") as archivo:
        return json.load(archivo)
    


def guardar_prestamos(prestamos):
    with open(Archivo_prestamos, "w", encoding="utf-8") as archivo:
        json.dump(prestamos, archivo, indent=4)



def gestionar_prestamos(usuario_actual):
    if usuario_actual != "administrador":
        print("Acceso denegado")
        return
    

    while True:
        print("\n--- GESTIÓN DE PRÉSTAMOS ---")
        print("1. Registrar préstamo")
        print("2. Devolver herramienta")
        print("3. Listar préstamos")
        print("4. Volver")


        try:
            opcion = int(input("Seleccione una opcion: "))
        except ValueError:
            print("Opcion invalida")
            continue


        if opcion == 1:
            crear_prestamo()
        elif opcion == 2:
            devolver_prestamo()
        elif opcion == 3:
            listar_prestamos()
        elif opcion == 4:
            break
        else:
            print("Opcion fuera de rango")



def crear_prestamo():
    prestamos = cargar_prestamos()
    usuarios = cargar_usuarios()
    herramientas = cargar_herramientas()

    print("\n--- REGISTRAR PRÉSTAMO ---")

    try:
        id_prestamo = int(input("ID del préstamo: "))
    except ValueError:
        print("ID inválido")
        return

    for p in prestamos:
        if p["id"] == id_prestamo:
            print("El ID del préstamo ya existe")
            return

    try:
        id_usuario = int(input("ID del usuario: "))
    except ValueError:
        print("ID inválido")
        return

    usuario_existe = False
    for u in usuarios:
        if u["id"] == id_usuario:
            usuario_existe = True
            break

    if not usuario_existe:
        print("Usuario no encontrado")
        return

    try:
        id_herramienta = int(input("ID de la herramienta: "))
    except ValueError:
        print("ID inválido")
        return

    herramienta = None
    for h in herramientas:
        if h["id"] == id_herramienta:
            herramienta = h
            break

    if herramienta is None:
        print("Herramienta no encontrada")
        return

    if herramienta["estado"] != "activa":
        print("La herramienta no está disponible")
        return

    try:
        cantidad = int(input("Cantidad a prestar: "))
    except ValueError:
        print("Cantidad inválida")
        return

    if cantidad > herramienta["cantidad"]:
        print("No hay suficiente stock")
        return

    fecha_inicio = input("Fecha de inicio (YYYY-MM-DD): ")
    fecha_devolucion = input("Fecha estimada de devolución (YYYY-MM-DD): ")

    prestamo = {
        "id": id_prestamo,
        "id_usuario": id_usuario,
        "id_herramienta": id_herramienta,
        "cantidad": cantidad,
        "fecha_inicio": fecha_inicio,
        "fecha_devolucion": fecha_devolucion,
        "estado": "activo"
    }

    herramienta["cantidad"] -= cantidad

    prestamos.append(prestamo)
    guardar_prestamos(prestamos)
    guardar_herramientas(herramientas)

    print("Préstamo registrado correctamente")


def devolver_prestamo():
    prestamos = cargar_prestamos()
    herramientas = cargar_herramientas()

    try:
        id_prestamo = int(input("ID del préstamo: "))
    except ValueError:
        print("ID inválido")
        return

    for p in prestamos:
        if p["id"] == id_prestamo and p["estado"] == "activo":
            for h in herramientas:
                if h["id"] == p["id_herramienta"]:
                    h["cantidad"] += p["cantidad"]
                    break

            p["estado"] = "devuelto"
            guardar_prestamos(prestamos)
            guardar_herramientas(herramientas)
            print("Préstamo devuelto correctamente")
            return

    print("Préstamo no encontrado o ya devuelto")


def listar_prestamos():
    prestamos = cargar_prestamos()

    if not prestamos:
        print("No hay préstamos registrados")
        return

    print("\n--- LISTADO DE PRÉSTAMOS ---")
    for p in prestamos:
        print(
            f"ID: {p['id']} | "
            f"Usuario: {p['id_usuario']} | "
            f"Herramienta: {p['id_herramienta']} | "
            f"Cantidad: {p['cantidad']} | "
            f"Estado: {p['estado']}"
        )


def solicitar_prestamo(usuario_actual):
    prestamos = cargar_prestamos()
    herramientas = cargar_herramientas()

    print("\n--- SOLICITAR PRÉSTAMO ---")

    try:
        id_herramienta = int(input("ID de la herramienta: "))
        cantidad = int(input("Cantidad solicitada: "))
    except ValueError:
        print("Datos inválidos")
        return

    herramienta_existe = False
    for h in herramientas:
        if h["id"] == id_herramienta:
            herramienta_existe = True
            break

    if not herramienta_existe:
        print("Herramienta no encontrada")
        return

    solicitud = {
        "id": len(prestamos) + 1,
        "id_usuario": usuario_actual["id"],
        "id_herramienta": id_herramienta,
        "cantidad": cantidad,
        "estado": "solicitado"
    }

    prestamos.append(solicitud)
    guardar_prestamos(prestamos)

    print("Solicitud registrada, pendiente de aprobación")        
        
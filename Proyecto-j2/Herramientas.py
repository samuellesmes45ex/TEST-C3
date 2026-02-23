import json
import os


Archivo_Herramientas = "herramientas.json"



def cargar_herramientas():
    if not os.path.exists(Archivo_Herramientas):
        return[]
    

    with open(Archivo_Herramientas, "r", encoding="utf-8") as archivo:
        return json.load(archivo)
    


def guardar_herramientas(herramientas):
    with open(Archivo_Herramientas, "w", encoding="utf-8") as archivo:
        json.dump(herramientas, archivo, indent=4, ensure_ascii=False)



def gestionar_herramientas(usuario_actual):
    if usuario_actual != "administrador":
        print("Acceso denegado: solo administradores")
        return
    

    while True:
        print("\n--- Gestion de herramientas ---")
        print("1. Crear herramienta")
        print("2. Listar herramientas")
        print("3. Buscar herramientas")
        print("4. Actualizar herramienta")
        print("5. Eliminar herramienta")
        print("6. Volver")


        try:
            opcion = int(input("Seleccione una opcion: "))
        except ValueError:
            print("Error: debe ingresar un numero")
            continue


        if opcion == 1:
            crear_herramienta()
        elif opcion == 2:
            listar_herramientas()
        elif opcion == 3:
            buscar_herramienta()
        elif opcion == 4:
            actualizar_herramienta()
        elif opcion == 5:
            eliminar_herramienta()
        elif opcion == 6:
            break
        else:
            print("Opcion fuera de rango")



def crear_herramienta():
    herramientas = cargar_herramientas()
    print("\n--- Crear Herramienta ---")


    id_herramienta = (input("ID de la Herramienta: ")).strip()

    for h in herramientas:
        if h["id"] == id_herramienta:
            print("Error: el ID ya existe, recuerda que debe ser unico")
            return

        

    nombre = input("Nombre: ").strip()
    

    estado = input("Estado (activa/inactiva): "). lower()
    if estado not in ["activa", "inactiva"]:
        print("Error: estado invalido, el Primer caracter al ingresar el Estado debe ser mayuscula")
        return
    


    

    herramienta = {
        "id": id_herramienta,
        "nombre": nombre,
        "estado": estado
    }


    herramientas.append(herramienta)
    guardar_herramientas(herramientas)


    print("Herramienta creada correctamente")



def listar_herramientas():
    herramientas = cargar_herramientas()


    if not herramientas:
        print("No hay herramientas registradas")
        return
    

    print("\n--- Lista de Herramientas ---")
    for h in herramientas:
        print(
            f"ID: {h['id']} | "
            f"Nombre: {h['nombre']} | "
            f"Estado: {h['estado']} | "
        )



def buscar_herramienta():
    herrramientas = cargar_herramientas()


    try:
        id_buscar = int(input("Ingrese el ID de la herramienta"))
    except ValueError:
        print("Error: el ID debe ser numerico")
        return
    

    for h in herrramientas:
        if h["id"] == id_buscar:
            print("\nHerramienta encontrada:")
            print(h)
            return
        

    print("Herramienta no encontrada")



def actualizar_herramienta():
    herramientas = cargar_herramientas()


    try:
        id_actualizar = int(input("ID de la herramienta a actualizar: "))
    except ValueError:
        print("Error: el ID debe ser numerico")
        return
    

    for h in herramientas:
        if h ["id"] == id_actualizar:
            h["nombre"] = input("Nuevo nombre: ").strip()
            h["categoria"] = input("Nueva categoria: ").strip()


            try:
                h["cantidad"] = int(input("Nueva cantidad: "))
            except ValueError:
                print("Cantidad invalida")
                return
            
            estado = input("Nuevo estado (activa/reparacion/fuera): ").lower()
            if estado not in ["activa", "reparacion", "fuera"]:
                print("Estado invalido")
                return
            h["estado"] = estado


            try:
                h["valor"] = float(input("Nuevo valor estimado: "))
            except ValueError:
                print("Valor invalido")
                return
            

            guardar_herramientas(herramientas)
            print("Herramienta actualizada correctamente")
            return
        

    print("Herramienta no encontrada")



def eliminar_herramienta():
    herramientas = cargar_herramientas()


    try:
        id_eliminar = int(input("ID de la herramienta a eliminar: "))
    except ValueError:
        print("Error: el ID debe ser numerico")
        return
    

    for h in herramientas:
        if h["id"] == id_eliminar:
            herramientas.remove(h)
            guardar_herramientas(herramientas)
            print("Herramienta eliminada correctamente")
            return
        

    print("Herramienta no encontrada")

        


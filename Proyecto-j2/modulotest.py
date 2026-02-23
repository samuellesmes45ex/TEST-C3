import json 
import os
from Herramientas import listar_herramientas, cargar_herramientas, crear_herramienta
Registrar_baja = "bajas.json"


def cargar_bajas():
    if not os.path.exists(Registrar_baja):
        return[]
    
    with open(Registrar_baja, "r", encoding="utf-8") as archivo:
        return json.load(archivo)



def guardar_bajas(usuarios):
    with open (Registrar_baja, "w", encoding="utf-8") as archivo:
        json.dump(usuarios, archivo, indent=4, ensure_ascii=False)

def Registrar_bajas():
    
    bajas = cargar_herramientas()
    print("\n--- Lista de Herramientas ---")
    for h in bajas:
        print(
            f"ID: {h['id']} | "
            f"Nombre: {h['nombre']} | "
            f"Estado: {h['estado']} | "
        )

    id = input("Seleccione ID de la herramienta: ")
        
    nombre = input("Ingrese el nombre de la herramienta a dar de baja, recuerde que debe ser la misma herramienta del ID seleccionado: ")

        

    estado = ("Dada de baja")
    
    fecha_baja = input("Fecha de baja (YYYY-MM-DD): ")
    motivo = input ("Motivo de la baja: ")
    


    baja = {
        "id": id,
        "nombre": nombre, 
        "estado": estado,
        "fecha": fecha_baja,
        "motivo": motivo
    }


    bajas.append(baja)
    guardar_bajas(bajas)


    print("Baja Registrada correctamente")


def listar_dadas_baja():
    bajas = cargar_bajas()


    if not bajas:
        print("No hay bajas registradas")
        return
    

    print("\n--- Lista de Dadas de baja ---")
    for h in bajas:
        print(
            f"ID: {h['id']} | "
            f"Nombre: {h['nombre']} | "
            f"Fecha baja: {h['fecha_baja']} | "
            f"Motivo: {h['motivo']} | "
        )
    

def menu_principal():
    while True:
        print("\n===== Selecciona la opcion que desea utilizar =====")
        print("1. Registrar Bajas")
        print("2. Herramientas Dadas de baja")
        print("3. Salir del programa")

        try:
            opcion = int(input("Seleccione una opción: "))
        except ValueError:
            print("Opción inválida")
            continue
        
        if opcion == 1:
            Registrar_bajas()
        
        elif opcion == 2:
            listar_dadas_baja()
        
        elif opcion == 3:
            print("Saliendo del programa")
            break
        else:
            print("Opcion no valida.")

menu_principal()


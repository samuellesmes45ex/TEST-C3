import json 
import os

Archivo_Usuarios = "usuarios.json"



def cargar_usuarios():
    if not os.path.exists(Archivo_Usuarios):
        return[]
    
    with open(Archivo_Usuarios, "r", encoding="utf-8") as archivo:
        return json.load(archivo)



def guardar_usuarios(usuarios):
    with open (Archivo_Usuarios, "w", encoding="utf-8") as archivo:
        json.dump(usuarios, archivo, indent=4, ensure_ascii=False)




def gestionar_usuarios(usuario_actual):
    if usuario_actual != "administrador":
        print("Acceso denegado: solo administradores")
        return
    
    while True:
        print("\n--- Gestion de Usuarios ---")
        print("1. Crear Usuario")
        print("2. Listar Usuarios")
        print("3. Buscar Usuarios")
        print("4. Actualizar Usuarios")
        print("5. Eliminar Usuarios")
        print("6. Volver")


        try:
            opcion = int(input("Seleccione una opcion:  "))
        except ValueError:
            print("Error: debe ingresar un numero")
            continue
        

        if opcion == 1:
            crear_usuario()
        elif opcion == 2:
            listar_usuarios()
        elif opcion == 3:
            buscar_usuarios()
        elif opcion == 4:
            actualizar_usuario()
        elif opcion == 5:
            eliminar_usuario()
        elif opcion == 6:
            break
        else:
            print("Opcion fuera de rango")
        


def crear_usuario():
    usuarios = cargar_usuarios()
    print("\n--- Crear Usuario ---")


    try:
        id_usuario = int(input("ID del usuario:  "))
    except ValueError:
        print("Error: el ID debe ser numerico")
        return
    

    for u in usuarios:
        if u["id"] == id_usuario:
            print("Error: el ID ya existe")
            return
        

    for u in usuarios:
        if u["id"] == id_usuario:
            print("Error: el ID ya existe")
            return
        
    
    nombres = input("Nombres: ").strip()
    apellidos = input("Apellidos ").strip()
    telefono = input("Telefono ").strip()
    direccion = input("Direccion ").strip()


    tipo = input("Tipo (administrador/residente): ").lower()
    if tipo not in ["administrador", "residente"]:
        print("Error: tipo de usuario invalido")
        return
    

    usuario = {
        "id": id_usuario,
        "nombres": nombres,
        "apellidos": apellidos,
        "telefono": telefono,
        "direccion": direccion,
        "tipo": tipo
    }


    usuarios.append(usuario)
    guardar_usuarios(usuarios)


    print("Usuario creado correctamente")



def listar_usuarios():
    usuarios = cargar_usuarios()


    if not usuarios:
        print("No hay usuarios registrados")
        return
    

    print("\n--- Lista de Usuarios ---")
    for u in usuarios:
        print(
            f"ID: {u['id']} "
            f"Nombre: {u['nombres']} {u['apellidos']} "
            f"Tipo: {u['tipo']}  "
        )



def buscar_usuarios():
    usuarios = cargar_usuarios()


    try:
        id_buscar = int(input("Ingrese el ID del usuario: "))
    except ValueError:
        print("Error: el ID debe ser numerico")
        return
    

    for u in usuarios:
        if u["id"] == id_buscar:
            print("\nUsuario encontrado:")
            print(u)
            return
        

    print("Usuario no encontrado")



def actualizar_usuario():
    usuarios = cargar_usuarios()


    try:
        id_actualizar = int(input("ID del usuario a actualizar: "))
    except ValueError:
        print("Error: El ID debe ser numerico")
        return
    

    for u in usuarios:
        if u["id"] == id_actualizar:
            u["nombres"] = input("Nuevos nombres: ").strip()
            u["apellidos"] = input("Nuevos apellidos: ").strip()
            u["telefono"] = input("Nuevo telefono: ").strip()
            u["direccion"] = input("Nueva direccion: ").strip()


            guardar_usuarios(usuarios)
            print("Usuario actualizado correctamente")
            return
        

    print("Usuario no encontrado")



def eliminar_usuario():
    usuarios = cargar_usuarios()


    try:
        id_eliminar = int(input("ID de usuario a eliminar: "))
    except ValueError:
        print("Error: El ID debe ser valor numerico")
        return
    

    for u in usuarios:
        if u["id"] == id_eliminar:
            usuarios.remove(u)
            guardar_usuarios(usuarios)
            print("Usuario eliminado correctamente")
            return
        

    print("Usuario no encontrado")
    


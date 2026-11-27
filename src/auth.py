def cargar_usuarios(ruta_fichero="data/usuarios.txt"):
    """Lee el fichero de usuarios y devuelve un diccionario con sus datos."""
    usuarios = {}
    try:
        with open(ruta_fichero, "r", encoding="utf-8") as fichero:
            for linea in fichero:
                linea = linea.strip()
                if not linea or linea.startswith("#"):
                    continue
                partes = linea.split(";")
                if len(partes) == 3:
                    usuario, password, rol = partes
                    usuarios[usuario] = {
                        "password": password,
                        "rol": rol.upper()
                    }
    except FileNotFoundError:
        print(f"Error: No se encontró el fichero de usuarios en '{ruta_fichero}'.")
    except OSError as e:
        print(f"Error al leer el fichero de usuarios: {e}")
    return usuarios


def iniciar_sesion(usuarios):
    """Solicita credenciales y devuelve (usuario, rol) si son válidas, o (None, None)."""
    if not usuarios:
        print("No hay usuarios cargados en el sistema.")
        return None, None

    usuario_input = input("Usuario: ").strip()
    password_input = input("Contraseña: ").strip()

    datos = usuarios.get(usuario_input)
    if datos and datos["password"] == password_input:
        print(f"Bienvenido, {usuario_input} ({datos['rol']}).")
        return usuario_input, datos["rol"]

    print("Credenciales incorrectas.")
    return None, None
class GestorUsuarios:
    def __init__(self, ruta_fichero="data/usuarios.txt"):
        self.ruta_fichero = ruta_fichero
        self.usuarios = {}

    def cargar_usuarios(self):
        try:
            fichero = open(self.ruta_fichero, "r", encoding="utf-8")
            for linea in fichero:
                linea = linea.strip()
                if linea != "" and not linea.startswith("#"):
                    partes = linea.split(";")
                    if len(partes) == 3:
                        usuario = partes[0]
                        password = partes[1]
                        rol = partes[2].upper()
                        self.usuarios[usuario] = {
                            "password": password,
                            "rol": rol
                        }
            fichero.close()
        except FileNotFoundError:
            print("Error: No se encontro el fichero de usuarios en", self.ruta_fichero)
        except OSError:
            print("Error al leer el fichero de usuarios.")

    def iniciar_sesion(self):
        if len(self.usuarios) == 0:
            print("No hay usuarios cargados en el sistema.")
            return None, None

        usuario_input = input("Usuario: ")
        password_input = input("Contrasena: ")

        if usuario_input in self.usuarios:
            datos = self.usuarios[usuario_input]
            if datos["password"] == password_input:
                print("Bienvenido,", usuario_input, "(" + datos["rol"] + ").")
                return usuario_input, datos["rol"]

        print("Credenciales incorrectas.")
        return None, None
from src.auth import GestorUsuarios
from src.juego import Partida
from src.estadisticas import Estadisticas
from src.logger import logger_sistema
from src.admin import panel_administrador


class aplicacion_tesoro:
    def __init__(self):
        self.logger = logger_sistema()
        self.gestor_usuarios = GestorUsuarios()
        self.gestor_usuarios.cargar_usuarios()
        self.lista_partidas = []
        self.usuario_actual = None
        self.rol_actual = None

    def seleccionar_dificultad(self):
        while True:
            print("\n--- SELECCIONA DIFICULTAD ---")
            print("1. Basica (5x5)")
            print("2. Media (8x8)")
            print("3. Avanzada (10x10)")
            print("0. Cancelar")
            opcion = input("Elige una opcion: ").strip()

            if opcion == "1":
                return "Basica", 5
            elif opcion == "2":
                return "Media", 8
            elif opcion == "3":
                return "Avanzada", 10
            elif opcion == "0":
                return None, None
            else:
                print("Opcion no valida. Intentalo de nuevo.")

    def mostrar_historial(self):
        if len(self.lista_partidas) == 0:
            print("\nNo hay partidas registradas en esta sesion.")
            return

        print("\n--- HISTORIAL DE PARTIDAS DE LA SESION ---")
        i = 0
        while i < len(self.lista_partidas):
            p = self.lista_partidas[i]
            print(
                str(i + 1) + ". Jugador: " + str(p.usuario)
                + " | Dificultad: " + str(p.dificultad)
                + " | Estado: " + str(p.estado)
                + " | Intentos: " + str(p.intentos)
            )
            i = i + 1

    def menu_sesion(self):
        cerrar_sesion = False
        while not cerrar_sesion:
            print("\n===============================")
            print("MENU PRINCIPAL - Usuario: " + str(self.usuario_actual) + " (" + str(self.rol_actual) + ")")
            print("===============================")
            print("1. Iniciar nueva partida")
            print("2. Consultar estadisticas de la sesion")
            print("3. Ver graficos de estadisticas")
            print("4. Consultar historial de partidas")
            if self.rol_actual == "ADMIN":
                print("5. Panel de administracion")
                print("6. Cerrar sesion")
                print("0. Salir de la aplicacion")
            else:
                print("5. Cerrar sesion")
                print("0. Salir de la aplicacion")

            opcion = input("Selecciona una opcion: ").strip()

            if opcion == "1":
                dificultad, tamano = self.seleccionar_dificultad()
                if dificultad is not None:
                    partida = Partida(self.usuario_actual, dificultad, tamano)
                    self.lista_partidas.append(partida)
                    self.logger.registrar(self.usuario_actual, "Inicia partida en dificultad " + dificultad)
                    partida.jugar(self.logger)

            elif opcion == "2":
                stats = Estadisticas(self.lista_partidas)
                stats.mostrar_resumen()
                self.logger.registrar(self.usuario_actual, "Consulta resumen de estadisticas")

            elif opcion == "3":
                stats = Estadisticas(self.lista_partidas)
                stats.generar_graficos()
                self.logger.registrar(self.usuario_actual, "Genera graficos de estadisticas")

            elif opcion == "4":
                self.mostrar_historial()
                self.logger.registrar(self.usuario_actual, "Consulta historial de partidas")

            elif opcion == "5" and self.rol_actual == "ADMIN":
                self.logger.registrar(self.usuario_actual, "Accede al panel de administracion")
                stats = Estadisticas(self.lista_partidas)
                admin = panel_administrador(self.lista_partidas)
                admin.abrir_panel(stats)

            elif (opcion == "5" and self.rol_actual != "ADMIN") or (opcion == "6" and self.rol_actual == "ADMIN"):
                self.logger.registrar(self.usuario_actual, "Cierra sesion")
                print("Sesion cerrada correctamente.")
                self.usuario_actual = None
                self.rol_actual = None
                cerrar_sesion = True

            elif opcion == "0":
                self.logger.registrar(self.usuario_actual, "Sale de la aplicacion")
                return True

            else:
                print("Opcion no valida.")

        return False

    def ejecutar(self):
        self.logger.registrar("SISTEMA", "Inicio de la aplicacion")
        salir_app = False

        while not salir_app:
            print("\n=== EL BUSCADOR DEL TESORO ===")
            print("1. Iniciar sesion")
            print("0. Salir")
            opcion = input("Selecciona una opcion: ").strip()

            if opcion == "1":
                usuario, rol = self.gestor_usuarios.iniciar_sesion()
                if usuario is not None:
                    self.usuario_actual = usuario
                    self.rol_actual = rol
                    self.logger.registrar(usuario, "Inicio de sesion correcto con rol " + str(rol))
                    salir_app = self.menu_sesion()
                else:
                    self.logger.registrar("DESCONOCIDO", "Intento de inicio de sesion fallido")
            elif opcion == "0":
                salir_app = True
            else:
                print("Opcion no valida.")

        self.logger.registrar("SISTEMA", "Fin de la aplicacion")
        print("Hasta pronto.")


if __name__ == "__main__":
    try:
        app = aplicacion_tesoro()
        app.ejecutar()
    except KeyboardInterrupt:
        print("\nAplicacion interrumpida por el usuario.")
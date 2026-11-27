class panel_administrador:
    def __init__(self, lista_partidas):
        self.lista_partidas = lista_partidas

    def listar_partidas(self):
        if len(self.lista_partidas) == 0:
            print("No hay partidas registradas en esta sesion.")
            return False

        print("\n--- LISTADO DE PARTIDAS ---")
        i = 0
        while i < len(self.lista_partidas):
            partida = self.lista_partidas[i]
            print(
                str(i + 1) + ". Usuario: " + str(partida.usuario)
                + " | Dificultad: " + str(partida.dificultad)
                + " | Estado: " + str(partida.estado)
                + " | Intentos: " + str(partida.intentos)
            )
            i = i + 1
        return True

    def ver_tablero_partida(self, partida):
        print("\n--- TABLERO COMPLETO (VISTA ADMIN) ---")
        print("Usuario: " + str(partida.usuario) + " | Estado: " + str(partida.estado))
        print("Leyenda: ~ Pendiente | X Explorada | T Tesoro")

        cabecera = "   "
        col = 1
        while col <= partida.tamano:
            cabecera = cabecera + str(col) + " "
            col = col + 1
        print(cabecera)

        fila = 0
        while fila < partida.tamano:
            linea = str(fila + 1) + "  "
            if fila + 1 >= 10:
                linea = str(fila + 1) + " "

            columna = 0
            while columna < partida.tamano:
                pos = (fila, columna)
                if pos == partida.tesoro:
                    simbolo = "T"
                elif pos in partida.probadas:
                    simbolo = "X"
                else:
                    simbolo = "~"
                linea = linea + simbolo + " "
                columna = columna + 1

            print(linea)
            fila = fila + 1

    def abrir_panel(self, gestor_estadisticas):
        salir_panel = False
        while not salir_panel:
            print("\n=== PANEL DE ADMINISTRACION ===")
            print("1. Ver estado de partidas y tablero con tesoro")
            print("2. Consultar estadisticas generales de la sesion")
            print("0. Volver al menu principal")
            opcion = input("Selecciona una opcion: ").strip()

            if opcion == "1":
                hay_partidas = self.listar_partidas()
                if hay_partidas:
                    try:
                        num = int(input("Numero de partida a inspeccionar (0 para cancelar): "))
                        if num == 0:
                            pass
                        elif 1 <= num <= len(self.lista_partidas):
                            self.ver_tablero_partida(self.lista_partidas[num - 1])
                        else:
                            print("Numero de partida fuera de rango.")
                    except ValueError:
                        print("Error: debes introducir un numero entero.")
            elif opcion == "2":
                gestor_estadisticas.mostrar_resumen()
            elif opcion == "0":
                salir_panel = True
            else:
                print("Opcion no valida.")
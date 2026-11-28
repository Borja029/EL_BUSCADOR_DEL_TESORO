import random


class Partida:
    def __init__(self, usuario, dificultad, tamano):
        self.usuario = usuario
        self.dificultad = dificultad
        self.tamano = tamano
        self.estado = "en_curso"
        self.intentos = 0
        self.probadas = []

        self.matriz = []
        for i in range(tamano):
            fila = []
            for j in range(tamano):
                fila.append("~")
            self.matriz.append(fila)

        fila_t = random.randint(0, tamano - 1)
        col_t = random.randint(0, tamano - 1)
        self.tesoro = (fila_t, col_t)

    def mostrar_tablero(self):
        cabecera = "   "
        for c in range(self.tamano):
            cabecera = cabecera + " " + str(c)
        print("\n" + cabecera)

        for f in range(self.tamano):
            linea = str(f) + " |"
            for c in range(self.tamano):
                linea = linea + " " + self.matriz[f][c]
            print(linea)

    def comprobar_pista(self, ultima_coord):
        dif_fila = ultima_coord[0] - self.tesoro[0]
        if dif_fila < 0:
            dif_fila = dif_fila * -1

        dif_col = ultima_coord[1] - self.tesoro[1]
        if dif_col < 0:
            dif_col = dif_col * -1

        if dif_fila <= 1 and dif_col <= 1:
            return "CERCA (el tesoro esta en una casilla adyacente)."
        else:
            return "LEJOS (no hay adyacencia con el tesoro)."

    def jugar(self, logger=None):
        while self.estado == "en_curso":
            self.mostrar_tablero()
            print("\nIntentos realizados:", self.intentos)
            print("1. Probar coordenadas")
            if self.intentos > 3:
                print("2. Solicitar pista")
            print("0. Abandonar partida")

            opcion = input("Elige una opcion: ")

            if opcion == "0":
                self.estado = "abandonada"
                print("Has abandonado la partida.")
                if logger is not None:
                    logger.registrar(self.usuario, "Partida abandonada tras " + str(self.intentos) + " intentos.")

            elif opcion == "2":
                if self.intentos <= 3:
                    print("Las pistas solo estan disponibles tras realizar mas de 3 intentos.")
                else:
                    ultima = self.probadas[-1]
                    mensaje = self.comprobar_pista(ultima)
                    print("PISTA respecto a tu ultima casilla", ultima, ":", mensaje)
                    if logger is not None:
                        logger.registrar(self.usuario, "Pista solicitada en " + str(ultima) + " -> " + mensaje)

            elif opcion == "1":
                try:
                    fila = int(input("Introduce fila (0 a " + str(self.tamano - 1) + "): "))
                    col = int(input("Introduce columna (0 a " + str(self.tamano - 1) + "): "))
                except ValueError:
                    print("Error: Debes introducir numeros enteros validos.")
                    continue

                if fila < 0 or fila >= self.tamano or col < 0 or col >= self.tamano:
                    print("Error: Coordenadas fuera de rango.")
                    continue

                coord = (fila, col)
                if coord in self.probadas:
                    print("Ya has comprobado esa casilla. Elige otra diferente.")
                    continue

                self.probadas.append(coord)
                self.intentos = self.intentos + 1

                if logger is not None:
                    logger.registrar(self.usuario, "Intento #" + str(self.intentos) + " en coordenadas " + str(coord))

                if coord == self.tesoro:
                    self.matriz[fila][col] = "T"
                    self.estado = "ganada"
                    self.mostrar_tablero()
                    print("\nENHORABUENA", self.usuario, "Has encontrado el tesoro en", self.intentos, "intentos.")
                    if logger is not None:
                        logger.registrar(self.usuario, "Partida GANADA en " + str(self.intentos) + " intentos.")
                else:
                    self.matriz[fila][col] = "X"
                    print("Agua... El tesoro no esta ahi. Sigue buscando.")
            else:
                print("Opcion no valida.")
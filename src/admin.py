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
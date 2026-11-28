import matplotlib.pyplot as plt


class Estadisticas:
    def __init__(self, partidas):
        self.partidas = partidas

    def mostrar_resumen(self):
        total_iniciadas = len(self.partidas)
        total_finalizadas = 0
        ganadas = 0
        abandonadas = 0
        total_intentos = 0
        intentos_ganadas = 0

        ganadas_basica = 0
        ganadas_media = 0
        ganadas_avanzada = 0

        partidas_por_usuario = {}

        for p in self.partidas:
            if p.usuario in partidas_por_usuario:
                partidas_por_usuario[p.usuario] = partidas_por_usuario[p.usuario] + 1
            else:
                partidas_por_usuario[p.usuario] = 1

            total_intentos = total_intentos + p.intentos

            if p.estado == "ganada":
                ganadas = ganadas + 1
                total_finalizadas = total_finalizadas + 1
                intentos_ganadas = intentos_ganadas + p.intentos

                if p.dificultad == "Basica":
                    ganadas_basica = ganadas_basica + 1
                elif p.dificultad == "Media":
                    ganadas_media = ganadas_media + 1
                elif p.dificultad == "Avanzada":
                    ganadas_avanzada = ganadas_avanzada + 1

            elif p.estado == "abandonada":
                abandonadas = abandonadas + 1
                total_finalizadas = total_finalizadas + 1

        if total_finalizadas > 0:
            porcentaje = (ganadas / total_finalizadas) * 100
        else:
            porcentaje = 0.0

        if ganadas > 0:
            media = intentos_ganadas / ganadas
        else:
            media = 0.0

        print("\n==========================================")
        print("       ESTADISTICAS DE LA SESION          ")
        print("==========================================")
        print("Total de partidas iniciadas:", total_iniciadas)
        print("Total de partidas finalizadas:", total_finalizadas)
        print("Partidas ganadas:", ganadas)
        print("Partidas abandonadas:", abandonadas)
        print("Porcentaje de partidas ganadas:", round(porcentaje, 2), "%")
        print("Numero total de intentos realizados:", total_intentos)
        print("Media de intentos en partidas ganadas:", round(media, 2))
        print("\nPartidas ganadas por dificultad:")
        print("  - Basica:", ganadas_basica)
        print("  - Media:", ganadas_media)
        print("  - Avanzada:", ganadas_avanzada)
        print("\nPartidas realizadas por usuario:")
        if len(partidas_por_usuario) == 0:
            print("  Ninguna partida registrada.")
        else:
            for u in partidas_por_usuario:
                print("  -", u, ":", partidas_por_usuario[u])
        print("==========================================\n")

    def generar_graficos(self):
        if len(self.partidas) == 0:
            print("No hay datos de partidas en esta sesion para generar graficos.")
            return

        ganadas = 0
        perdidas = 0
        total_basica = 0
        total_media = 0
        total_avanzada = 0

        for p in self.partidas:
            if p.estado == "ganada":
                ganadas = ganadas + 1
            elif p.estado == "abandonada":
                perdidas = perdidas + 1

            if p.dificultad == "Basica":
                total_basica = total_basica + 1
            elif p.dificultad == "Media":
                total_media = total_media + 1
            elif p.dificultad == "Avanzada":
                total_avanzada = total_avanzada + 1

        plt.figure(1)
        plt.bar(["Ganadas", "Perdidas (Abandonadas)"], [ganadas, perdidas], color=["green", "red"])
        plt.title("Partidas Ganadas vs Perdidas")
        plt.xlabel("Resultado")
        plt.ylabel("Cantidad de partidas")

        plt.figure(2)
        plt.bar(["Basica", "Media", "Avanzada"], [total_basica, total_media, total_avanzada], color=["blue", "orange", "purple"])
        plt.title("Partidas Realizadas por Dificultad")
        plt.xlabel("Nivel de dificultad")
        plt.ylabel("Cantidad de partidas")

        plt.show()
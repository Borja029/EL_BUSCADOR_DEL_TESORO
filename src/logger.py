import logging
import os



class logger_sistema:
    def __init__(self):
        if not os.path.exists("logs"):
            os.makedirs("logs")

        logging.basicConfig(
            filename="logs/actividad.log",
            level=logging.INFO,
            format="%(asctime)s - %(levelname)s - %(message)s"
        )

    def registrar(self, usuario, mensaje):
        texto = "Usuario: " + str(usuario) + " | " + str(mensaje)
        logging.info(texto)
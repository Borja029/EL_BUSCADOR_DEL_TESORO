# EL_BUSCADOR_DEL_TESORO
Proyecto de SGE
Aplicacion de consola en Python para gestionar un juego de busqueda del tesoro en una matriz bidimensional, con control de acceso por roles (USER y ADMIN), registro de actividad mediante logging, panel de administracion y estadisticas graficas en memoria.

## Instalacion

1. Tener instalado Python 3.
2. Instalar la libreria necesaria para los graficos desde la terminal en la carpeta raiz del proyecto:

```bash
pip install -r requirements.txt
```

## Configuracion de usuarios

Los usuarios registrados se guardan en el fichero `data/usuarios.txt` con el formato `usuario;contrasena;rol`:

```text
admin;admin;ADMIN
borja;1234;USER
david;1234;USER
```

* **ADMIN**: puede jugar partidas, consultar estadisticas y acceder al panel de administracion para ver los tableros con la posicion real del tesoro.
* **USER**: puede jugar partidas, pedir pistas tras mas de 3 intentos y consultar el historial y estadisticas de la sesion.

## Ejecucion

Ejecutar el archivo principal desde la carpeta raiz del proyecto:

```bash
python main.py
```

Las partidas y estadisticas se almacenan unicamente en memoria durante la ejecucion y no se guardan al cerrar la aplicacion. Los eventos del sistema se registran en `logs/actividad.log`.

## Tabla de reparto de requisitos

| Requisito | Descripcion | Responsable | Archivos |
| :--- | :--- | :--- | :--- |
| Req001 | Sistema de autenticacion y gestion de usuarios | Borja | data/usuarios.txt, src/auth.py |
| Req002 | Configuracion de la partida y niveles de dificultad | Borja | src/juego.py, main.py |
| Req003 | Desarrollo de la partida | Borja | src/juego.py |
| Req004 | Sistema de pistas | Borja | src/juego.py |
| Req005 | Funcionalidades del administrador | David | src/admin.py |
| Req006 | Sistema de registro y trazabilidad | David | src/logger.py, src/juego.py, main.py |
| Req007 | Sistema de estadisticas | Borja | src/estadisticas.py |
| Req008 | Gestion de partidas y datos en memoria | Borja y David | src/juego.py, src/estadisticas.py, main.py |
| Req009 | Menu principal | David | main.py, src/admin.py |
| Doc | Organizacion modular y documentacion | David | README.md |
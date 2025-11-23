# ATM Project - Option A (Backend básico + GUI)

Proyecto ATM sencillo usando JSON como base de datos y FreeSimpleGUI como GUI.

Estructura:
- atm.py           : Lógica del cajero 
- gui.py           : Interfaz con FreeSimpleGUI
- utils.py         : Funciones auxiliares como hashing, fecha y formato moneda
- data_store.py    : Lectura/escritura JSON con ruta segura y auto-reparación
- errors.py        : Excepciones 
- create_db.py     : Genera accounts.json de ejemplo
- accounts.json    : Base de datos ejemplo
- requirements.txt : Dependencias
Uso:
1. Ejecuta `python create_db.py` si quieres regenerar accounts.json de ejemplo.
2. Ejecuta `python gui.py` para abrir la interfaz (asegúrate de instalar FreeSimpleGUI).

Notas:
- Ruta del archivo JSON es relativa a la ubicación de los módulos, por lo que puedes ejecutar el proyecto desde cualquier carpeta.
- El proyecto incluye validaciones y manejo de errores.
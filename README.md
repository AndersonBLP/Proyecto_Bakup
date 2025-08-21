# Backup Automático de Carpetas

Este script en Python realiza un respaldo automático de todas las carpetas dentro de una ruta origen, copiando solo los archivos nuevos o modificados a una ruta destino, y organizando los backups por año y mes.

## ¿Qué hace el script?
- Recorre todas las carpetas dentro de la ruta origen.
- Copia todos los archivos nuevos al backup.
- Si un archivo ya existe en el backup y fue modificado, crea una copia con sufijo (ejemplo: archivo (modificado 1).txt) en la misma carpeta del backup.
- Organiza los respaldos en la ruta destino por año y mes.
- Guarda un log de errores en `backup_log.txt` indicando archivos/rutas que no se pudieron copiar (por ejemplo, por nombre demasiado largo).

## Configuración
1. Edita las siguientes líneas en el script para definir tus rutas:
   ```python
   origen = r"C:\ruta\de\origen"
   backup_base = r"C:\ruta\de\destino"
   ```
2. Asegúrate de tener Python instalado (recomendado 3.8 o superior).

## Ejecución manual
Puedes ejecutar el script manualmente desde la terminal de Windows:
```powershell
python "C:\ruta\del\script\backup.py"
```

## Programar ejecución automática (lunes a viernes a las 5pm)
1. Abre el **Programador de tareas de Windows** (Task Scheduler).
2. Crea una nueva tarea básica.
3. En "Desencadenar", selecciona "Diariamente" y configura para que se repita cada 1 día.
4. En "Configurar para", selecciona "Lunes a viernes".
5. En "Hora de inicio", pon 17:00 (5pm).
6. En "Acción", selecciona "Iniciar un programa" y busca tu ejecutable de Python (por ejemplo: `C:\Python313\python.exe`).
7. En "Agregar argumentos", pon la ruta de tu script:
   ```
   "C:\ruta\del\script\backup.py"
   ```
8. Guarda la tarea.

## Ejecución automática con archivo .bat y Task Scheduler

Puedes crear un archivo por lotes (.bat) para ejecutar el script Python fácilmente desde el Programador de tareas de Windows.

### Ejemplo de archivo `backup_launcher.bat`
```bat
@echo off
python "C:\Users\ALorenzo\Desktop\Proyec_Bakup\backup.py"
```

1. Guarda este archivo en la misma carpeta que el script.
2. En el Programador de tareas, en "Acción" selecciona "Iniciar un programa" y elige el archivo `.bat` en vez del ejecutable de Python.

Esto simplifica la configuración y permite modificar la lógica de ejecución si lo necesitas en el futuro.

## Notas
- El log de errores se guarda en la carpeta destino como `backup_log.txt`.
- Si tienes rutas o nombres de archivos muy largos, Windows puede impedir la copia. Revisa el log para detalles.
- El script no borra archivos del backup si se eliminan en la carpeta origen.

---
Cualquier duda o mejora, puedes consultar el script o pedir ayuda.

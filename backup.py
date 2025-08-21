import os
import shutil
from datetime import datetime

# Ruta de la carpeta que quieres respaldar
origen = r"C:\Users\ALorenzo\Desktop\ANDEDV\caso desarrollo"
# Ruta donde quieres guardar los respaldos
backup_base = r"Z:\Backup\ALorenzo\BK_GLPI"
# Ruta del archivo de log
log_path = os.path.join(backup_base, "backup_log.txt")

# Función para crear un nombre con sufijo si ya existe
def obtener_nombre_modificado(destino):
    base, ext = os.path.splitext(destino)
    contador = 1
    nuevo_destino = f"{base} (modificado {contador}){ext}"
    while os.path.exists(nuevo_destino):
        contador += 1
        nuevo_destino = f"{base} (modificado {contador}){ext}"
    return nuevo_destino

# Abrimos el log para escribir
with open(log_path, "a", encoding="utf-8") as log:
    log.write(f"\n--- Ejecución: {datetime.now()} ---\n")
    # 1. Recorremos todas las carpetas dentro de la ruta origen
    for nombre_carpeta in os.listdir(origen):
        ruta_carpeta = os.path.join(origen, nombre_carpeta)
        if os.path.isdir(ruta_carpeta):
            fecha_mod = datetime.fromtimestamp(os.path.getmtime(ruta_carpeta))
            año = fecha_mod.strftime("%Y")
            mes = fecha_mod.strftime("%B")
            backup_folder = os.path.join(backup_base, año, mes, nombre_carpeta)
            os.makedirs(backup_folder, exist_ok=True)
            # Recorremos todos los archivos y subcarpetas
            for root, dirs, files in os.walk(ruta_carpeta):
                rel_path = os.path.relpath(root, ruta_carpeta)
                backup_subfolder = os.path.join(backup_folder, rel_path)
                os.makedirs(backup_subfolder, exist_ok=True)
                for file in files:
                    origen_archivo = os.path.join(root, file)
                    destino_archivo = os.path.join(backup_subfolder, file)
                    try:
                        if not os.path.exists(destino_archivo):
                            shutil.copy2(origen_archivo, destino_archivo)
                        else:
                            origen_mtime = os.path.getmtime(origen_archivo)
                            destino_mtime = os.path.getmtime(destino_archivo)
                            if origen_mtime > destino_mtime:
                                nuevo_destino = obtener_nombre_modificado(destino_archivo)
                                shutil.copy2(origen_archivo, nuevo_destino)
                    except Exception as e:
                        error_msg = str(e)
                        if 'File name too long' in error_msg or 'WinError 3' in error_msg:
                            log.write(f"Error al copiar {origen_archivo} a {destino_archivo}: {error_msg}\n")
                        else:
                            log.write(f"Error al copiar {origen_archivo} a {destino_archivo}: {error_msg}\n")

print("Backup de carpetas realizado correctamente. Revisa el log para detalles de errores.")

@echo off
setlocal

:: Montar unidad de red si no está disponible
net use Z: \\servidor\Backup /user:BDINET\ALORENZO Longaniza2125 >nul 2>&1

:: Definir rutas
set PYTHON_SCRIPT=C:\Users\ALorenzo\Desktop\Proyec_Bakup\backup.py
set LOG_PATH=C:\Users\ALorenzo\Desktop\Proyec_Bakup\backup_log.txt

:: Crear carpeta de log si no existe
if not exist "Z:\Backup\ALorenzo\BK_GLPI" (
    mkdir "Z:\Backup\ALorenzo\BK_GLPI"
)

:: Ejecutar script y registrar salida
echo [%date% %time%] Iniciando ejecución del script >> %LOG_PATH%
python.exe "%PYTHON_SCRIPT%" >> %LOG_PATH% 2>&1

if %errorlevel% equ 0 (
    echo [%date% %time%] Ejecución completada exitosamente >> %LOG_PATH%
) else (
    echo [%date% %time%] Error durante la ejecución. Código de salida: %errorlevel% >> %LOG_PATH%
)

endlocal

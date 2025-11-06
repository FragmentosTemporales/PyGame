import os
import winshell
from win32com.client import Dispatch

# Ruta del ejecutable
exe_path = os.path.join(os.getcwd(), "dist", "PyGames.exe")

# Ruta del escritorio
desktop = winshell.desktop()

# Ruta del acceso directo
shortcut_path = os.path.join(desktop, "PyGames.lnk")

# Crear el acceso directo
shell = Dispatch('WScript.Shell')
shortcut = shell.CreateShortCut(shortcut_path)
shortcut.TargetPath = exe_path
shortcut.WorkingDirectory = os.path.dirname(exe_path)
shortcut.IconLocation = exe_path
shortcut.Description = "Colección de Juegos Clásicos - TikTakToe, Piedra Papel Tijera y Buscaminas"
shortcut.save()

print(f"✅ Acceso directo creado en el escritorio: {shortcut_path}")
print(f"📁 Ejecutable ubicado en: {exe_path}")
print(f"\n🎮 Juegos incluidos:")
print("   ⭕ TikTakToe (3 en Línea)")
print("   🪨 Piedra, Papel o Tijera")
print("   💣 Buscaminas")


# 🎮 PyGames - Colección de Juegos Clásicos

## ✅ Ejecutable Creado Exitosamente

Tu colección de juegos ha sido compilada como un ejecutable de Windows.

### 🎯 Juegos Incluidos:

1. **⭕ TikTakToe (3 en Línea)** ❌
   - Juega contra una IA inteligente
   - Sistema aleatorio de inicio de partida
   - Contador de victorias, derrotas y empates

2. **🪨 Piedra, Papel o Tijera** 📄✂️
   - Juego clásico contra la computadora
   - Estadísticas detalladas
   - Diálogos interactivos cada 5 partidas

3. **💣 Buscaminas (Minesweeper)** 💣
   - 3 niveles de dificultad (Fácil, Medio, Difícil)
   - Sistema de banderas con clic derecho
   - Expansión automática de celdas vacías
   - Números con colores diferentes

### 📍 Ubicación de los archivos:

- **Ejecutable principal:** `dist/PyGames.exe`
- **Acceso directo en el escritorio:** `PyGames.lnk`

### 🚀 Cómo usar:

1. **Desde el escritorio:** Haz doble clic en el acceso directo "PyGames" que se creó en tu escritorio.

2. **Desde la carpeta:** Ve a la carpeta `dist/` y ejecuta `PyGames.exe`.

### 📦 Características del ejecutable:

- ✅ **Archivo único** - Todo está empaquetado en un solo .exe
- ✅ **Sin consola** - Solo se abre la ventana del juego (sin CMD)
- ✅ **Portátil** - Puedes copiar el .exe a cualquier PC con Windows
- ✅ **No requiere Python** - Funciona sin tener Python instalado
- ✅ **3 Juegos completos** - TikTakToe, Piedra Papel Tijera y Buscaminas
- ✅ **Menú principal intuitivo** - Fácil navegación entre juegos

### 📂 Estructura de carpetas generadas:

```text
PyGame/
├── app.py                          # Código fuente con los 3 juegos
├── crear_acceso_directo.py         # Script para crear acceso directo
├── PyGames.spec                    # Configuración de PyInstaller
├── build/                          # Archivos temporales de compilación
├── dist/                           # CARPETA CON EL EJECUTABLE
│   └── PyGames.exe                # ⭐ TU EJECUTABLE AQUÍ
└── venv/                           # Entorno virtual
```

### 🔄 Para recompilar el ejecutable (si haces cambios):

Si modificas el código en `app.py`, ejecuta:

```bash
"C:/Users/Cristian Rivera/Desktop/PyGame/venv/Scripts/python.exe" -m PyInstaller --onefile --windowed --name "PyGames" app.py
```

O simplemente:

```bash
"C:/Users/Cristian Rivera/Desktop/PyGame/venv/Scripts/python.exe" -m PyInstaller PyGames.spec
```

### 🎨 Icono Personalizado:

✅ **¡Tu aplicación ya tiene un icono personalizado!**

- El icono tiene un diseño circular con degradado azul-morado
- Incluye el símbolo de juegos 🎮
- Archivo del icono: `game_icon.ico`
- Vista previa: `icon_preview.png`

**Para crear un nuevo icono:**

1. Modifica el archivo `crear_icono.py` a tu gusto
2. Ejecuta: `python crear_icono.py`
3. Recompila con:

```bash
pyinstaller --onefile --windowed --name "PyGames" --icon=game_icon.ico --clean app.py
```

### 📋 Notas importantes:

- El archivo .exe pesa aproximadamente 20-25 MB (incluye Python y Tkinter)
- Es completamente autónomo y portable
- Windows Defender puede escanearlo la primera vez (es normal)
- El ejecutable funciona en Windows 10 y 11
- Todos los juegos tienen sus propias estadísticas y diálogos de finalización

### 🎮 ¡Disfruta tus juegos!

Ya puedes compartir este ejecutable con amigos o instalarlo en cualquier computadora Windows.

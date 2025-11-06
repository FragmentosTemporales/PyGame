# 🎮 PyGames - Colección de Juegos Clásicos

Una colección de tres juegos clásicos con interfaz gráfica moderna creada con Python y Tkinter.

## 🎯 Juegos Incluidos

### 1. ⭕ TikTakToe (3 en Línea) ❌

- Juega contra una **IA inteligente** que usa estrategias de bloqueo y victoria
- Sistema **aleatorio de inicio**: cada partida comienza aleatoriamente (tú o la IA)
- Indicador visual de turno con colores
- **Contador de estadísticas**: victorias, derrotas y empates
- Diálogo de finalización con opciones de nueva partida o volver al menú

### 2. 🪨 Piedra, Papel o Tijera 📄✂️

- Juego clásico contra la computadora
- Interfaz visual que muestra ambas elecciones
- **Estadísticas detalladas** en tiempo real
- **Diálogo interactivo cada 5 partidas** con opción de continuar o volver
- Botón para reiniciar estadísticas

### 3. 💣 Buscaminas (Minesweeper) 💣

- **3 niveles de dificultad**:
  - 😊 **Fácil**: 8x8 con 10 minas
  - 😐 **Medio**: 12x12 con 20 minas
  - 😰 **Difícil**: 16x16 con 40 minas
- **Controles intuitivos**:
  - Clic izquierdo: revelar celda
  - Clic derecho: colocar/quitar bandera
- **Expansión automática** cuando se revela una celda vacía
- **Números con colores** diferentes para mejor visibilidad
- Contador de minas restantes
- Colocación inteligente de minas (evita la primera celda)
- Estadísticas de partidas ganadas y perdidas

## 🚀 Características Generales

- ✨ **Interfaz moderna** con esquemas de color atractivos
- 🎨 **Diseño responsivo** adaptado a cada juego
- 📊 **Estadísticas persistentes** durante la sesión
- 🔄 **Navegación fluida** entre juegos
- 💬 **Diálogos interactivos** al finalizar partidas
- 🎯 **Menú principal intuitivo** para seleccionar juegos

## 📋 Requisitos

- Python 3.7 o superior
- tkinter (incluido en la mayoría de instalaciones de Python)

## 🔧 Instalación y Uso

### Opción 1: Ejecutar desde el código fuente

```bash
# Clonar o descargar el repositorio
cd PyGame

# Ejecutar la aplicación
python app.py
```

### Opción 2: Usar el ejecutable (Windows)

1. Descarga `PyGames.exe` desde la carpeta `dist/`
2. Haz doble clic en el ejecutable
3. ¡Disfruta jugando!

El ejecutable es **completamente portátil** y no requiere tener Python instalado.

## 🛠️ Compilar el Ejecutable

Si deseas compilar el ejecutable tú mismo:

```bash
# Crear entorno virtual (opcional pero recomendado)
python -m venv venv
source venv/Scripts/activate  # En Windows

# Instalar PyInstaller
pip install pyinstaller

# Compilar
pyinstaller --onefile --windowed --name "PyGames" app.py

# Crear acceso directo en el escritorio (opcional)
python crear_acceso_directo.py
```

El ejecutable se generará en la carpeta `dist/`.

## 📁 Estructura del Proyecto

```text
PyGame/
├── app.py                      # Código principal con los 3 juegos
├── crear_acceso_directo.py     # Script para crear acceso directo
├── crear_icono.py              # Script para generar iconos personalizados
├── PyGames.spec                # Configuración de PyInstaller
├── README.md                   # Este archivo
├── README_EJECUTABLE.md        # Documentación del ejecutable
├── requirements.txt            # Dependencias del proyecto
├── build/                      # Archivos temporales de compilación
├── dist/                       # Ejecutable compilado
│   └── PyGames.exe            # ⭐ Ejecutable final
└── venv/                       # Entorno virtual (si se usa)
```

## 🎮 Cómo Jugar

### TikTakToe

1. Selecciona "TikTakToe" en el menú principal
2. Un mensaje te indicará quién comienza
3. Haz clic en una celda vacía para hacer tu jugada
4. La IA responderá automáticamente
5. ¡Intenta hacer 3 en línea!

### Piedra, Papel o Tijera

1. Selecciona "Piedra, Papel o Tijera" en el menú
2. Haz clic en tu elección (Piedra, Papel o Tijera)
3. Mira el resultado y las estadísticas
4. Cada 5 partidas se mostrará un resumen

### Buscaminas

1. Selecciona "Buscaminas" en el menú
2. Elige tu nivel de dificultad
3. Haz clic izquierdo para revelar celdas
4. Haz clic derecho para marcar minas con banderas
5. ¡Revela todas las celdas sin minas para ganar!

## 🎨 Personalización

Puedes personalizar los colores y estilos editando el archivo `app.py`. Cada juego tiene su propia sección con configuración de colores.

## 📝 Notas Técnicas

- **Algoritmo de IA en TikTakToe**: Implementa minimax simplificado con priorización de esquinas y centro
- **Expansión recursiva en Buscaminas**: Usa flood-fill para revelar áreas vacías
- **Generación de tablero**: Las minas se colocan después del primer clic para garantizar jugabilidad

## 🐛 Solución de Problemas

**El ejecutable no abre:**

- Verifica que Windows Defender no lo haya bloqueado
- Intenta ejecutar como administrador

**Errores al compilar:**

- Asegúrate de tener la última versión de PyInstaller
- Usa `--clean` para limpiar archivos temporales

**Problemas con tkinter:**

- En Linux: `sudo apt-get install python3-tk`
- En macOS: tkinter viene incluido con Python de python.org

## 📄 Licencia

Este proyecto es de código abierto y está disponible para uso personal y educativo.

## 🤝 Contribuciones

¡Las contribuciones son bienvenidas! Si deseas agregar un nuevo juego o mejorar los existentes, no dudes en hacerlo.

## 👨‍💻 Autor

Cristian Rivera

## 🎉 ¡Disfruta Jugando!

Si te gusta este proyecto, ¡compártelo con tus amigos y diviértanse juntos!

---

**Versión:** 1.0.0  
**Última actualización:** Noviembre 2025

# 🎮 PyGames - Guía de Usuario

## 🚀 Inicio Rápido

### Ejecutar el Juego

**Opción 1 - Desde el Escritorio:**
1. Busca el icono "PyGames" en tu escritorio
2. Haz doble clic
3. Selecciona el juego que quieras jugar

**Opción 2 - Desde la Carpeta:**
1. Navega a: `C:\Users\Cristian Rivera\Desktop\PyGame\dist`
2. Haz doble clic en `PyGames.exe`
3. Selecciona el juego que quieras jugar

## 🎯 Juegos Disponibles

### 1. ⭕ TikTakToe (3 en Línea) ❌

**Objetivo:** Hacer 3 en línea (horizontal, vertical o diagonal) antes que la IA.

**Cómo Jugar:**
1. Selecciona "TikTakToe" en el menú principal
2. Un mensaje te indicará quién comienza (aleatorio)
3. Haz clic en una celda vacía para colocar tu "X"
4. La IA colocará su "O" automáticamente
5. ¡Intenta hacer 3 en línea!

**Consejos:**
- La IA es inteligente, intentará bloquearte
- El centro y las esquinas son posiciones estratégicas
- Piensa dos movimientos adelante

**Controles:**
- **Clic izquierdo:** Colocar tu ficha (X)
- **Botón "Nueva Partida":** Reiniciar el tablero
- **Botón "Menú Principal":** Volver al menú

**Al Finalizar:**
Aparecerá un diálogo con opciones:
- **Sí:** Nueva partida
- **No:** Volver al menú
- **Cancelar:** Seguir viendo el resultado

---

### 2. 🪨 Piedra, Papel o Tijera 📄✂️

**Objetivo:** Ganar más partidas que la computadora.

**Cómo Jugar:**
1. Selecciona "Piedra, Papel o Tijera" en el menú
2. Haz clic en tu elección:
   - 🪨 **Piedra:** Gana a Tijera
   - 📄 **Papel:** Gana a Piedra
   - ✂️ **Tijera:** Gana a Papel
3. Mira el resultado instantáneo
4. Las estadísticas se actualizan automáticamente

**Reglas:**
- Piedra aplasta Tijera
- Papel envuelve Piedra
- Tijera corta Papel

**Controles:**
- **Botones de juego:** Seleccionar tu jugada
- **Reiniciar Estadísticas:** Poner todo en 0
- **Volver al Menú:** Regresar al menú principal

**Cada 5 Partidas:**
Aparecerá un resumen con opciones:
- **Sí:** Continuar jugando
- **No:** Volver al menú
- **Cancelar:** Reiniciar estadísticas y continuar

---

### 3. 💣 Buscaminas (Minesweeper) 💣

**Objetivo:** Revelar todas las celdas sin minas sin hacer clic en ninguna mina.

**Cómo Jugar:**

#### Paso 1: Seleccionar Dificultad
1. Selecciona "Buscaminas" en el menú principal
2. Elige tu nivel:
   - 😊 **Fácil:** 8x8 - 10 minas
   - 😐 **Medio:** 12x12 - 20 minas
   - 😰 **Difícil:** 16x16 - 40 minas

#### Paso 2: Jugar
1. **Clic izquierdo** en una celda para revelarla
2. Si aparece un **número**, indica cuántas minas hay alrededor
3. Si aparece **vacío**, se expanden automáticamente las celdas adyacentes
4. **Clic derecho** para colocar una bandera 🚩 donde creas que hay una mina

#### Entender los Números:
- **1** (azul): 1 mina alrededor
- **2** (verde): 2 minas alrededor
- **3** (rojo): 3 minas alrededor
- **4** (morado): 4 minas alrededor
- **5** (naranja): 5 minas alrededor
- **6** (turquesa): 6 minas alrededor
- **7** (negro): 7 minas alrededor
- **8** (gris): 8 minas alrededor

**Estrategias:**
- Empieza por las esquinas
- Usa las banderas para marcar minas seguras
- Los números te ayudan a deducir dónde están las minas
- Si un número coincide con las banderas alrededor, puedes revelar el resto

**Controles:**
- **Clic izquierdo:** Revelar celda
- **Clic derecho:** Colocar/quitar bandera
- **Nueva Partida:** Reiniciar el juego
- **Menú Principal:** Volver al menú

**Victoria:**
- Revelas todas las celdas sin minas
- Las banderas no necesitan estar todas colocadas

**Derrota:**
- Haces clic en una mina 💣
- Se revelan todas las minas automáticamente

**Al Finalizar:**
Aparecerá un diálogo con opciones:
- **Sí:** Nueva partida (mismo nivel)
- **No:** Volver al menú
- **Cancelar:** Seguir viendo el tablero

---

## 📊 Estadísticas

Cada juego mantiene sus propias estadísticas durante la sesión:

- **TikTakToe:** Victorias, Derrotas, Empates
- **Piedra Papel Tijera:** Victorias, Derrotas, Empates
- **Buscaminas:** Partidas Ganadas, Partidas Perdidas

Las estadísticas se reinician cuando cierras el programa.

---

## ⚙️ Configuración

### Cambiar el Nivel en Buscaminas
Vuelve al menú principal y selecciona Buscaminas nuevamente para elegir otra dificultad.

### Reiniciar Estadísticas
- **TikTakToe/Buscaminas:** Las estadísticas se mantienen hasta que cierras el programa
- **Piedra Papel Tijera:** Usa el botón "Reiniciar Estadísticas"

---

## 🐛 Solución de Problemas

### El programa no abre
**Problema:** Windows Defender bloquea el ejecutable  
**Solución:** Haz clic derecho → Propiedades → Desbloquear → Aplicar

**Problema:** "Editor desconocido"  
**Solución:** Haz clic en "Más información" → "Ejecutar de todas formas"

### El programa se cierra solo
**Problema:** Error de ejecución  
**Solución:** Asegúrate de que estás usando Windows 10 u 11

### Las ventanas no se ven bien
**Problema:** Resolución de pantalla baja  
**Solución:** Usa zoom del sistema o una resolución mayor

---

## 🎯 Atajos de Teclado

Actualmente no hay atajos de teclado implementados. Todos los controles son con el mouse.

---

## 💡 Consejos Generales

1. **Para mejores resultados en TikTakToe:**
   - Controla el centro del tablero
   - Fuerza al oponente a defenderse
   - Crea amenazas dobles

2. **Para Piedra Papel Tijera:**
   - No hay patrón, es aleatorio
   - ¡Confía en tu instinto!

3. **Para Buscaminas:**
   - Ten paciencia y analiza los números
   - Las esquinas son más seguras al inicio
   - Usa las banderas liberalmente

---

## 📞 Soporte

Si encuentras algún bug o tienes sugerencias, contacta al desarrollador.

---

## 🎉 ¡Disfruta Jugando!

Esperamos que disfrutes de esta colección de juegos clásicos. ¡Que te diviertas!

---

**Versión:** 1.0.0  
**Fecha:** Noviembre 2025  
**Desarrollador:** Cristian Rivera

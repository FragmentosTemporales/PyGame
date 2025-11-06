import tkinter as tk
from tkinter import messagebox
import random

class PiedraPapelTijera:
    def __init__(self):
        self.choices = ["Piedra", "Papel", "Tijera"]
        self.user_wins = 0
        self.pc_wins = 0
        self.empates = 0

    def play(self, user_choice):
        pc_choice = random.choice(self.choices)

        if user_choice.lower() == pc_choice.lower():
            self.empates += 1
            result = "🥲 Empate"
        elif (user_choice.lower() == "piedra" and pc_choice.lower() == "tijera") or \
             (user_choice.lower() == "papel" and pc_choice.lower() == "piedra") or \
             (user_choice.lower() == "tijera" and pc_choice.lower() == "papel"):
            self.user_wins += 1
            result = "🥳 ¡Ganaste!"
        else:
            self.pc_wins += 1
            result = "😢 ¡Perdiste!"

        return result, pc_choice

    def reset_stats(self):
        self.user_wins = 0
        self.pc_wins = 0
        self.empates = 0


class Buscaminas:
    def __init__(self, filas=10, columnas=10, num_minas=15):
        self.filas = filas
        self.columnas = columnas
        self.num_minas = num_minas
        self.tablero = [[0 for _ in range(columnas)] for _ in range(filas)]
        self.revelado = [[False for _ in range(columnas)] for _ in range(filas)]
        self.banderas = [[False for _ in range(columnas)] for _ in range(filas)]
        self.minas = set()
        self.juego_iniciado = False
        self.juego_terminado = False
        self.victoria = False
        
    def iniciar_juego(self, primera_fila, primera_col):
        """Coloca las minas evitando la primera celda clickeada y sus adyacentes"""
        if self.juego_iniciado:
            return
        
        # Celdas prohibidas (primera celda y sus adyacentes)
        prohibidas = set()
        for df in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                nf, nc = primera_fila + df, primera_col + dc
                if 0 <= nf < self.filas and 0 <= nc < self.columnas:
                    prohibidas.add((nf, nc))
        
        # Colocar minas aleatoriamente
        while len(self.minas) < self.num_minas:
            fila = random.randint(0, self.filas - 1)
            col = random.randint(0, self.columnas - 1)
            if (fila, col) not in prohibidas and (fila, col) not in self.minas:
                self.minas.add((fila, col))
                self.tablero[fila][col] = -1  # -1 representa una mina
        
        # Calcular números para celdas adyacentes
        for fila, col in self.minas:
            for df in [-1, 0, 1]:
                for dc in [-1, 0, 1]:
                    nf, nc = fila + df, col + dc
                    if 0 <= nf < self.filas and 0 <= nc < self.columnas:
                        if self.tablero[nf][nc] != -1:
                            self.tablero[nf][nc] += 1
        
        self.juego_iniciado = True
    
    def revelar_celda(self, fila, col):
        """Revela una celda y expande si es necesario"""
        if not self.juego_iniciado:
            self.iniciar_juego(fila, col)
        
        if self.juego_terminado or self.revelado[fila][col] or self.banderas[fila][col]:
            return False
        
        self.revelado[fila][col] = True
        
        # Si es una mina, el juego termina
        if self.tablero[fila][col] == -1:
            self.juego_terminado = True
            return True  # Devuelve True para indicar que se clickeó una mina
        
        # Si es 0, expandir recursivamente
        if self.tablero[fila][col] == 0:
            self._expandir(fila, col)
        
        # Verificar victoria
        self._verificar_victoria()
        
        return False
    
    def _expandir(self, fila, col):
        """Expande las celdas adyacentes cuando se revela un 0"""
        for df in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if df == 0 and dc == 0:
                    continue
                nf, nc = fila + df, col + dc
                if 0 <= nf < self.filas and 0 <= nc < self.columnas:
                    if not self.revelado[nf][nc] and not self.banderas[nf][nc]:
                        self.revelado[nf][nc] = True
                        if self.tablero[nf][nc] == 0:
                            self._expandir(nf, nc)
    
    def alternar_bandera(self, fila, col):
        """Coloca o quita una bandera"""
        if not self.revelado[fila][col] and not self.juego_terminado:
            self.banderas[fila][col] = not self.banderas[fila][col]
            return True
        return False
    
    def _verificar_victoria(self):
        """Verifica si el jugador ganó"""
        for fila in range(self.filas):
            for col in range(self.columnas):
                # Si hay una celda sin mina que no está revelada, no ha ganado
                if self.tablero[fila][col] != -1 and not self.revelado[fila][col]:
                    return
        
        self.victoria = True
        self.juego_terminado = True
    
    def contar_banderas(self):
        """Cuenta el número de banderas colocadas"""
        count = 0
        for fila in range(self.filas):
            for col in range(self.columnas):
                if self.banderas[fila][col]:
                    count += 1
        return count
    
    def revelar_todas_minas(self):
        """Revela todas las minas (cuando pierdes)"""
        for fila, col in self.minas:
            self.revelado[fila][col] = True


class TikTakToe:
    def __init__(self):
        self.board = [" " for _ in range(9)]
        self.current_winner = None
        self.player = "X"
        self.ai = "O"
        self.current_turn = self.player

    def available_moves(self):
        return [i for i, spot in enumerate(self.board) if spot == " "]

    def empty_squares(self):
        return " " in self.board

    def num_empty_squares(self):
        return self.board.count(" ")

    def make_move(self, square, letter):
        if self.board[square] == " ":
            self.board[square] = letter
            if self.winner(square, letter):
                self.current_winner = letter
            return True
        return False

    def winner(self, square, letter):
        # Verificar fila
        row_ind = square // 3
        row = self.board[row_ind * 3:(row_ind + 1) * 3]
        if all([spot == letter for spot in row]):
            return True
        
        # Verificar columna
        col_ind = square % 3
        column = [self.board[col_ind + i * 3] for i in range(3)]
        if all([spot == letter for spot in column]):
            return True
        
        # Verificar diagonales
        if square % 2 == 0:
            diagonal1 = [self.board[i] for i in [0, 4, 8]]
            if all([spot == letter for spot in diagonal1]):
                return True
            diagonal2 = [self.board[i] for i in [2, 4, 6]]
            if all([spot == letter for spot in diagonal2]):
                return True
        
        return False

    def reset_board(self):
        self.board = [" " for _ in range(9)]
        self.current_winner = None
        self.current_turn = self.player

    def get_ai_move(self):
        # Minimax simple: primero intenta ganar, luego bloquear, sino movimiento aleatorio
        # Intentar ganar
        for move in self.available_moves():
            test_board = self.board.copy()
            test_board[move] = self.ai
            if self._check_winner_temp(test_board, move, self.ai):
                return move
        
        # Intentar bloquear
        for move in self.available_moves():
            test_board = self.board.copy()
            test_board[move] = self.player
            if self._check_winner_temp(test_board, move, self.player):
                return move
        
        # Tomar el centro si está disponible
        if 4 in self.available_moves():
            return 4
        
        # Tomar una esquina
        corners = [i for i in [0, 2, 6, 8] if i in self.available_moves()]
        if corners:
            return random.choice(corners)
        
        # Cualquier movimiento disponible
        return random.choice(self.available_moves())

    def _check_winner_temp(self, board, square, letter):
        # Verificar fila
        row_ind = square // 3
        row = board[row_ind * 3:(row_ind + 1) * 3]
        if all([spot == letter for spot in row]):
            return True
        
        # Verificar columna
        col_ind = square % 3
        column = [board[col_ind + i * 3] for i in range(3)]
        if all([spot == letter for spot in column]):
            return True
        
        # Verificar diagonales
        if square % 2 == 0:
            diagonal1 = [board[i] for i in [0, 4, 8]]
            if all([spot == letter for spot in diagonal1]):
                return True
            diagonal2 = [board[i] for i in [2, 4, 6]]
            if all([spot == letter for spot in diagonal2]):
                return True
        
        return False


class BuscaminasGUI:
    def __init__(self, root, dificultad="medio"):
        self.root = root
        self.root.title("💣 Buscaminas")
        self.root.configure(bg="#2C3E50")
        
        # Configuración según dificultad
        if dificultad == "facil":
            self.filas, self.columnas, self.num_minas = 8, 8, 10
        elif dificultad == "medio":
            self.filas, self.columnas, self.num_minas = 12, 12, 20
        else:  # dificil
            self.filas, self.columnas, self.num_minas = 16, 16, 40
        
        self.game = Buscaminas(self.filas, self.columnas, self.num_minas)
        self.buttons = []
        self.partidas_ganadas = 0
        self.partidas_perdidas = 0
        
        # Ajustar tamaño de ventana según dificultad
        ancho = self.columnas * 30 + 100
        alto = self.filas * 30 + 250
        self.root.geometry(f"{ancho}x{alto}")
        
        # Frame superior con info
        top_frame = tk.Frame(root, bg="#34495E")
        top_frame.pack(pady=10, padx=10, fill=tk.X)
        
        # Título
        title_label = tk.Label(
            top_frame,
            text="💣 BUSCAMINAS 💣",
            font=("Arial", 20, "bold"),
            bg="#34495E",
            fg="#ECF0F1"
        )
        title_label.pack(pady=5)
        
        # Info frame
        info_frame = tk.Frame(top_frame, bg="#34495E")
        info_frame.pack(pady=5)
        
        self.minas_label = tk.Label(
            info_frame,
            text=f"🚩 Minas: {self.num_minas}",
            font=("Arial", 12, "bold"),
            bg="#34495E",
            fg="#E74C3C"
        )
        self.minas_label.grid(row=0, column=0, padx=20)
        
        self.estado_label = tk.Label(
            info_frame,
            text="😊 ¡Buena suerte!",
            font=("Arial", 12, "bold"),
            bg="#34495E",
            fg="#F39C12"
        )
        self.estado_label.grid(row=0, column=1, padx=20)
        
        self.stats_label = tk.Label(
            info_frame,
            text=f"✅ Ganadas: {self.partidas_ganadas} | ❌ Perdidas: {self.partidas_perdidas}",
            font=("Arial", 11),
            bg="#34495E",
            fg="#ECF0F1"
        )
        self.stats_label.grid(row=0, column=2, padx=20)
        
        # Instrucciones
        instrucciones = tk.Label(
            top_frame,
            text="Clic Izquierdo: Revelar | Clic Derecho: Bandera",
            font=("Arial", 9),
            bg="#34495E",
            fg="#95A5A6"
        )
        instrucciones.pack(pady=3)
        
        # Frame del tablero
        board_frame = tk.Frame(root, bg="#2C3E50")
        board_frame.pack(pady=10)
        
        # Crear botones del tablero
        for fila in range(self.filas):
            fila_buttons = []
            for col in range(self.columnas):
                btn = tk.Button(
                    board_frame,
                    text="",
                    font=("Arial", 10, "bold"),
                    width=2,
                    height=1,
                    bg="#7F8C8D",
                    fg="white",
                    relief=tk.RAISED,
                    bd=3
                )
                btn.grid(row=fila, column=col, padx=1, pady=1)
                
                # Bind eventos
                btn.bind("<Button-1>", lambda e, f=fila, c=col: self.click_izquierdo(f, c))
                btn.bind("<Button-3>", lambda e, f=fila, c=col: self.click_derecho(f, c))
                
                fila_buttons.append(btn)
            self.buttons.append(fila_buttons)
        
        # Botones de control
        controls_frame = tk.Frame(root, bg="#2C3E50")
        controls_frame.pack(pady=10)
        
        btn_nueva = tk.Button(
            controls_frame,
            text="🔄 Nueva Partida",
            font=("Arial", 11, "bold"),
            bg="#27AE60",
            fg="white",
            command=self.nueva_partida
        )
        btn_nueva.grid(row=0, column=0, padx=5)
        
        btn_menu = tk.Button(
            controls_frame,
            text="⬅️ Menú Principal",
            font=("Arial", 11, "bold"),
            bg="#8E44AD",
            fg="white",
            command=self.volver_menu
        )
        btn_menu.grid(row=0, column=1, padx=5)
    
    def click_izquierdo(self, fila, col):
        """Maneja el clic izquierdo (revelar celda)"""
        if self.game.juego_terminado:
            return
        
        es_mina = self.game.revelar_celda(fila, col)
        
        if es_mina:
            # Clickeó una mina - Game Over
            self.game.revelar_todas_minas()
            self.actualizar_tablero()
            self.estado_label.config(text="💥 ¡BOOM! Perdiste", fg="#E74C3C")
            self.partidas_perdidas += 1
            self.actualizar_stats()
            self.root.after(1500, self.mostrar_dialogo_fin_perdida)
        elif self.game.victoria:
            # Ganó
            self.actualizar_tablero()
            self.estado_label.config(text="🎉 ¡VICTORIA!", fg="#2ECC71")
            self.partidas_ganadas += 1
            self.actualizar_stats()
            self.root.after(1500, self.mostrar_dialogo_fin_victoria)
        else:
            self.actualizar_tablero()
    
    def click_derecho(self, fila, col):
        """Maneja el clic derecho (colocar/quitar bandera)"""
        if self.game.alternar_bandera(fila, col):
            self.actualizar_boton(fila, col)
            banderas_usadas = self.game.contar_banderas()
            self.minas_label.config(text=f"🚩 Minas: {self.num_minas - banderas_usadas}")
    
    def actualizar_tablero(self):
        """Actualiza todos los botones del tablero"""
        for fila in range(self.filas):
            for col in range(self.columnas):
                self.actualizar_boton(fila, col)
    
    def actualizar_boton(self, fila, col):
        """Actualiza un botón específico"""
        btn = self.buttons[fila][col]
        
        if self.game.banderas[fila][col]:
            btn.config(text="🚩", bg="#E74C3C", relief=tk.RAISED)
        elif self.game.revelado[fila][col]:
            valor = self.game.tablero[fila][col]
            btn.config(relief=tk.SUNKEN, bg="#ECF0F1")
            
            if valor == -1:
                btn.config(text="💣", bg="#E74C3C", fg="white")
            elif valor == 0:
                btn.config(text="", bg="#BDC3C7")
            else:
                colores = {
                    1: "#3498DB", 2: "#27AE60", 3: "#E74C3C",
                    4: "#8E44AD", 5: "#D35400", 6: "#16A085",
                    7: "#2C3E50", 8: "#95A5A6"
                }
                btn.config(text=str(valor), fg=colores.get(valor, "black"))
    
    def nueva_partida(self):
        """Reinicia el juego"""
        self.game = Buscaminas(self.filas, self.columnas, self.num_minas)
        self.estado_label.config(text="😊 ¡Buena suerte!", fg="#F39C12")
        self.minas_label.config(text=f"🚩 Minas: {self.num_minas}")
        
        for fila in range(self.filas):
            for col in range(self.columnas):
                btn = self.buttons[fila][col]
                btn.config(text="", bg="#7F8C8D", relief=tk.RAISED, fg="white")
    
    def actualizar_stats(self):
        """Actualiza las estadísticas"""
        self.stats_label.config(
            text=f"✅ Ganadas: {self.partidas_ganadas} | ❌ Perdidas: {self.partidas_perdidas}"
        )
    
    def mostrar_dialogo_fin_victoria(self):
        """Muestra diálogo al ganar"""
        respuesta = messagebox.askyesnocancel(
            "¡VICTORIA!",
            f"🎉 ¡Felicidades! Has ganado.\n\n"
            f"Estadísticas:\n"
            f"✅ Ganadas: {self.partidas_ganadas}\n"
            f"❌ Perdidas: {self.partidas_perdidas}\n\n"
            f"¿Qué deseas hacer?\n\n"
            f"✅ Sí = Nueva partida\n"
            f"❌ No = Volver al menú\n"
            f"🚫 Cancelar = Continuar viendo",
            icon='info'
        )
        
        if respuesta is True:
            self.nueva_partida()
        elif respuesta is False:
            self.volver_menu()
    
    def mostrar_dialogo_fin_perdida(self):
        """Muestra diálogo al perder"""
        respuesta = messagebox.askyesnocancel(
            "Game Over",
            f"💥 ¡Boom! Has perdido.\n\n"
            f"Estadísticas:\n"
            f"✅ Ganadas: {self.partidas_ganadas}\n"
            f"❌ Perdidas: {self.partidas_perdidas}\n\n"
            f"¿Qué deseas hacer?\n\n"
            f"✅ Sí = Nueva partida\n"
            f"❌ No = Volver al menú\n"
            f"🚫 Cancelar = Continuar viendo",
            icon='warning'
        )
        
        if respuesta is True:
            self.nueva_partida()
        elif respuesta is False:
            self.volver_menu()
    
    def volver_menu(self):
        """Vuelve al menú principal"""
        self.root.destroy()
        mostrar_menu()


class PiedraPapelTijeraGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Piedra, Papel o Tijera")
        self.root.geometry("600x800")
        self.root.configure(bg="#2C3E50")
        
        self.game = PiedraPapelTijera()
        self.partidas_jugadas = 0
        self.mostrar_dialogo_cada = 5  # Mostrar diálogo cada 5 partidas
        
        # Título
        title_label = tk.Label(
            root,
            text="🎮 Piedra, Papel o Tijera 🎮",
            font=("Arial", 24, "bold"),
            bg="#2C3E50",
            fg="#ECF0F1"
        )
        title_label.pack(pady=20)
        
        # Frame para mostrar elecciones
        choices_frame = tk.Frame(root, bg="#2C3E50")
        choices_frame.pack(pady=20)
        
        tk.Label(
            choices_frame,
            text="Tu elección:",
            font=("Arial", 14),
            bg="#2C3E50",
            fg="#ECF0F1"
        ).grid(row=0, column=0, padx=20)
        
        tk.Label(
            choices_frame,
            text="PC eligió:",
            font=("Arial", 14),
            bg="#2C3E50",
            fg="#ECF0F1"
        ).grid(row=0, column=1, padx=20)
        
        self.user_choice_label = tk.Label(
            choices_frame,
            text="---",
            font=("Arial", 18, "bold"),
            bg="#34495E",
            fg="#3498DB",
            width=12,
            height=2
        )
        self.user_choice_label.grid(row=1, column=0, padx=20, pady=10)
        
        self.pc_choice_label = tk.Label(
            choices_frame,
            text="---",
            font=("Arial", 18, "bold"),
            bg="#34495E",
            fg="#E74C3C",
            width=12,
            height=2
        )
        self.pc_choice_label.grid(row=1, column=1, padx=20, pady=10)
        
        # Resultado
        self.result_label = tk.Label(
            root,
            text="¡Elige tu jugada!",
            font=("Arial", 18, "bold"),
            bg="#2C3E50",
            fg="#F39C12"
        )
        self.result_label.pack(pady=20)
        
        # Botones de juego
        buttons_frame = tk.Frame(root, bg="#2C3E50")
        buttons_frame.pack(pady=20)
        
        btn_piedra = tk.Button(
            buttons_frame,
            text="🪨 Piedra",
            font=("Arial", 14, "bold"),
            bg="#3498DB",
            fg="white",
            width=12,
            height=2,
            command=lambda: self.jugar("Piedra")
        )
        btn_piedra.grid(row=0, column=0, padx=10, pady=10)
        
        btn_papel = tk.Button(
            buttons_frame,
            text="📄 Papel",
            font=("Arial", 14, "bold"),
            bg="#2ECC71",
            fg="white",
            width=12,
            height=2,
            command=lambda: self.jugar("Papel")
        )
        btn_papel.grid(row=0, column=1, padx=10, pady=10)
        
        btn_tijera = tk.Button(
            buttons_frame,
            text="✂️ Tijera",
            font=("Arial", 14, "bold"),
            bg="#E74C3C",
            fg="white",
            width=12,
            height=2,
            command=lambda: self.jugar("Tijera")
        )
        btn_tijera.grid(row=0, column=2, padx=10, pady=10)
        
        # Estadísticas
        stats_frame = tk.Frame(root, bg="#34495E", relief=tk.RIDGE, bd=3)
        stats_frame.pack(pady=20, padx=20, fill=tk.BOTH)
        
        tk.Label(
            stats_frame,
            text="📊 Estadísticas",
            font=("Arial", 16, "bold"),
            bg="#34495E",
            fg="#ECF0F1"
        ).pack(pady=10)
        
        self.stats_label = tk.Label(
            stats_frame,
            text="Victorias: 0 | Derrotas: 0 | Empates: 0",
            font=("Arial", 12),
            bg="#34495E",
            fg="#ECF0F1"
        )
        self.stats_label.pack(pady=10)
        
        # Botón de reiniciar
        btn_reset = tk.Button(
            root,
            text="🔄 Reiniciar Estadísticas",
            font=("Arial", 12, "bold"),
            bg="#95A5A6",
            fg="white",
            command=self.reiniciar_stats
        )
        btn_reset.pack(pady=10)
        
        # Botón de volver al menú
        btn_menu = tk.Button(
            root,
            text="⬅️ Volver al Menú",
            font=("Arial", 12, "bold"),
            bg="#7F8C8D",
            fg="white",
            command=self.volver_menu
        )
        btn_menu.pack(pady=5)
    
    def jugar(self, user_choice):
        result, pc_choice = self.game.play(user_choice)
        
        self.user_choice_label.config(text=user_choice)
        self.pc_choice_label.config(text=pc_choice)
        self.result_label.config(text=result)
        
        self.actualizar_stats()
        
        # Incrementar contador de partidas y verificar si mostrar diálogo
        self.partidas_jugadas += 1
        if self.partidas_jugadas >= self.mostrar_dialogo_cada:
            self.root.after(1500, self.mostrar_dialogo_continuar)
    
    def actualizar_stats(self):
        stats_text = f"Victorias: {self.game.user_wins} | Derrotas: {self.game.pc_wins} | Empates: {self.game.empates}"
        self.stats_label.config(text=stats_text)
    
    def reiniciar_stats(self):
        respuesta = messagebox.askyesno(
            "Reiniciar",
            "¿Estás seguro de que quieres reiniciar las estadísticas?"
        )
        if respuesta:
            self.game.reset_stats()
            self.actualizar_stats()
            self.user_choice_label.config(text="---")
            self.pc_choice_label.config(text="---")
            self.result_label.config(text="¡Elige tu jugada!")
            self.partidas_jugadas = 0

    def mostrar_dialogo_continuar(self):
        self.partidas_jugadas = 0  # Reiniciar contador
        
        respuesta = messagebox.askyesnocancel(
            "Continuar Jugando",
            f"Has jugado {self.mostrar_dialogo_cada} partidas.\n\n"
            f"Estadísticas actuales:\n"
            f"Victorias: {self.game.user_wins} | Derrotas: {self.game.pc_wins} | Empates: {self.game.empates}\n\n"
            f"¿Qué deseas hacer?\n\n"
            f"✅ Sí = Continuar jugando\n"
            f"❌ No = Volver al menú\n"
            f"🚫 Cancelar = Reiniciar estadísticas y continuar",
            icon='question'
        )
        
        if respuesta is True:  # Sí - Continuar jugando
            pass  # No hacer nada, seguir jugando
        elif respuesta is False:  # No - Volver al menú
            self.volver_menu()
        elif respuesta is None:  # Cancelar - Reiniciar estadísticas
            self.game.reset_stats()
            self.actualizar_stats()
            self.user_choice_label.config(text="---")
            self.pc_choice_label.config(text="---")
            self.result_label.config(text="¡Elige tu jugada!")

    def volver_menu(self):
        self.root.destroy()
        mostrar_menu()


class TikTakToeGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("TikTakToe - 3 en Línea")
        self.root.geometry("500x650")
        self.root.configure(bg="#1A1A2E")
        
        self.game = TikTakToe()
        self.buttons = []
        self.player_wins = 0
        self.ai_wins = 0
        self.empates = 0
        self.primer_juego = True  # Para controlar el primer juego
        
        # Título
        title_label = tk.Label(
            root,
            text="⭕ TikTakToe ❌",
            font=("Arial", 28, "bold"),
            bg="#1A1A2E",
            fg="#EAEAEA"
        )
        title_label.pack(pady=15)
        
        # Info del turno
        self.turn_label = tk.Label(
            root,
            text="Tu turno (X)",
            font=("Arial", 16, "bold"),
            bg="#1A1A2E",
            fg="#16213E"
        )
        self.turn_label.pack(pady=10)
        
        # Tablero
        board_frame = tk.Frame(root, bg="#1A1A2E")
        board_frame.pack(pady=20)
        
        for i in range(9):
            btn = tk.Button(
                board_frame,
                text=" ",
                font=("Arial", 32, "bold"),
                width=4,
                height=2,
                bg="#0F3460",
                fg="#EAEAEA",
                activebackground="#16213E",
                command=lambda pos=i: self.player_move(pos)
            )
            btn.grid(row=i // 3, column=i % 3, padx=5, pady=5)
            self.buttons.append(btn)
        
        # Estadísticas
        stats_frame = tk.Frame(root, bg="#16213E", relief=tk.RIDGE, bd=3)
        stats_frame.pack(pady=15, padx=20, fill=tk.BOTH)
        
        tk.Label(
            stats_frame,
            text="📊 Marcador",
            font=("Arial", 14, "bold"),
            bg="#16213E",
            fg="#EAEAEA"
        ).pack(pady=8)
        
        self.stats_label = tk.Label(
            stats_frame,
            text="Tú: 0 | IA: 0 | Empates: 0",
            font=("Arial", 12),
            bg="#16213E",
            fg="#EAEAEA"
        )
        self.stats_label.pack(pady=8)
        
        # Botones de control
        controls_frame = tk.Frame(root, bg="#1A1A2E")
        controls_frame.pack(pady=10)
        
        btn_reset = tk.Button(
            controls_frame,
            text="🔄 Nueva Partida",
            font=("Arial", 11, "bold"),
            bg="#E94560",
            fg="white",
            command=self.reset_game
        )
        btn_reset.grid(row=0, column=0, padx=5)
        
        btn_menu = tk.Button(
            controls_frame,
            text="⬅️ Menú Principal",
            font=("Arial", 11, "bold"),
            bg="#533483",
            fg="white",
            command=self.volver_menu
        )
        btn_menu.grid(row=0, column=1, padx=5)
        
        # Decidir quién comienza en el primer juego
        self.decidir_quien_comienza()
    
    def decidir_quien_comienza(self):
        """Decide aleatoriamente quién comienza la partida"""
        quien_comienza = random.choice([self.game.player, self.game.ai])
        
        if quien_comienza == self.game.ai:
            # La IA comienza
            if self.primer_juego:
                messagebox.showinfo(
                    "Inicio de Partida",
                    "🎲 La IA comienza esta partida!\n\nLa IA hará el primer movimiento."
                )
            self.turn_label.config(text="La IA comienza (O)", fg="#E94560")
            self.root.after(800, self.ai_move)
        else:
            # El jugador comienza
            if self.primer_juego:
                messagebox.showinfo(
                    "Inicio de Partida",
                    "🎲 Tú comienzas esta partida!\n\nHaz tu primer movimiento."
                )
            self.turn_label.config(text="Tu turno (X)", fg="#00D9FF")
        
        self.primer_juego = False
    
    def player_move(self, position):
        if self.game.board[position] == " " and not self.game.current_winner:
            self.game.make_move(position, self.game.player)
            self.buttons[position].config(text="X", fg="#00D9FF", state="disabled")
            
            if self.game.current_winner:
                self.end_game("¡Ganaste! 🎉")
                self.player_wins += 1
                self.actualizar_stats()
            elif not self.game.empty_squares():
                self.end_game("¡Empate! 🤝")
                self.empates += 1
                self.actualizar_stats()
            else:
                self.turn_label.config(text="Turno de la IA (O)", fg="#E94560")
                self.root.after(500, self.ai_move)
    
    def ai_move(self):
        if not self.game.current_winner and self.game.empty_squares():
            ai_position = self.game.get_ai_move()
            self.game.make_move(ai_position, self.game.ai)
            self.buttons[ai_position].config(text="O", fg="#E94560", state="disabled")
            
            if self.game.current_winner:
                self.end_game("¡La IA ganó! 🤖")
                self.ai_wins += 1
                self.actualizar_stats()
            elif not self.game.empty_squares():
                self.end_game("¡Empate! 🤝")
                self.empates += 1
                self.actualizar_stats()
            else:
                self.turn_label.config(text="Tu turno (X)", fg="#00D9FF")
    
    def end_game(self, message):
        self.turn_label.config(text=message, fg="#F39C12")
        for btn in self.buttons:
            btn.config(state="disabled")
        
        # Mostrar diálogo después de un pequeño delay
        self.root.after(1000, lambda: self.mostrar_dialogo_fin(message))
    
    def mostrar_dialogo_fin(self, mensaje):
        respuesta = messagebox.askyesnocancel(
            "Partida Finalizada",
            f"{mensaje}\n\n¿Qué deseas hacer?\n\n✅ Sí = Nueva partida\n❌ No = Volver al menú\n🚫 Cancelar = Continuar viendo",
            icon='question'
        )
        
        if respuesta is True:  # Sí - Nueva partida
            self.reset_game()
        elif respuesta is False:  # No - Volver al menú
            self.volver_menu()
        # Si es None (Cancelar), no hace nada
    
    def reset_game(self):
        self.game.reset_board()
        for btn in self.buttons:
            btn.config(text=" ", state="normal", fg="#EAEAEA")
        
        # Decidir aleatoriamente quién comienza la nueva partida
        self.decidir_quien_comienza()
    
    def actualizar_stats(self):
        stats_text = f"Tú: {self.player_wins} | IA: {self.ai_wins} | Empates: {self.empates}"
        self.stats_label.config(text=stats_text)
    
    def volver_menu(self):
        self.root.destroy()
        mostrar_menu()


class MenuPrincipal:
    def __init__(self, root):
        self.root = root
        self.root.title("Menú de Juegos")
        self.root.geometry("650x650")
        self.root.configure(bg="#16213E")
        
        # Título principal
        title_label = tk.Label(
            root,
            text="🎮 MENÚ DE JUEGOS 🎮",
            font=("Arial", 32, "bold"),
            bg="#16213E",
            fg="#EAEAEA"
        )
        title_label.pack(pady=30)
        
        subtitle_label = tk.Label(
            root,
            text="Selecciona un juego para empezar",
            font=("Arial", 14),
            bg="#16213E",
            fg="#94A3B8"
        )
        subtitle_label.pack(pady=10)
        
        # Frame para botones
        buttons_frame = tk.Frame(root, bg="#16213E")
        buttons_frame.pack(pady=30)
        
        # Botón TikTakToe
        btn_tiktaktoe = tk.Button(
            buttons_frame,
            text="⭕ TikTakToe ❌\n(3 en Línea)",
            font=("Arial", 15, "bold"),
            bg="#0F3460",
            fg="#EAEAEA",
            width=22,
            height=3,
            command=self.abrir_tiktaktoe,
            cursor="hand2"
        )
        btn_tiktaktoe.pack(pady=12)
        
        # Botón Piedra Papel Tijera
        btn_ppt = tk.Button(
            buttons_frame,
            text="🪨 📄 ✂️\nPiedra, Papel o Tijera",
            font=("Arial", 15, "bold"),
            bg="#533483",
            fg="#EAEAEA",
            width=22,
            height=3,
            command=self.abrir_piedra_papel_tijera,
            cursor="hand2"
        )
        btn_ppt.pack(pady=12)
        
        # Botón Buscaminas
        btn_buscaminas = tk.Button(
            buttons_frame,
            text="💣 Buscaminas 💣\n(Minesweeper)",
            font=("Arial", 15, "bold"),
            bg="#E67E22",
            fg="#EAEAEA",
            width=22,
            height=3,
            command=self.mostrar_dificultad_buscaminas,
            cursor="hand2"
        )
        btn_buscaminas.pack(pady=12)
        
        # Botón salir
        btn_salir = tk.Button(
            root,
            text="❌ Salir",
            font=("Arial", 12, "bold"),
            bg="#E94560",
            fg="white",
            command=root.quit
        )
        btn_salir.pack(pady=20)
    
    def abrir_tiktaktoe(self):
        self.root.destroy()
        root = tk.Tk()
        app = TikTakToeGUI(root)
        root.mainloop()
    
    def abrir_piedra_papel_tijera(self):
        self.root.destroy()
        root = tk.Tk()
        app = PiedraPapelTijeraGUI(root)
        root.mainloop()
    
    def mostrar_dificultad_buscaminas(self):
        """Muestra ventana para seleccionar dificultad del buscaminas"""
        ventana_dificultad = tk.Toplevel(self.root)
        ventana_dificultad.title("Seleccionar Dificultad")
        ventana_dificultad.geometry("400x350")
        ventana_dificultad.configure(bg="#34495E")
        ventana_dificultad.transient(self.root)
        ventana_dificultad.grab_set()
        
        tk.Label(
            ventana_dificultad,
            text="Selecciona la Dificultad",
            font=("Arial", 18, "bold"),
            bg="#34495E",
            fg="#ECF0F1"
        ).pack(pady=20)
        
        # Botón Fácil
        btn_facil = tk.Button(
            ventana_dificultad,
            text="😊 FÁCIL\n8x8 - 10 minas",
            font=("Arial", 14, "bold"),
            bg="#27AE60",
            fg="white",
            width=20,
            height=3,
            command=lambda: self.abrir_buscaminas("facil", ventana_dificultad)
        )
        btn_facil.pack(pady=10)
        
        # Botón Medio
        btn_medio = tk.Button(
            ventana_dificultad,
            text="😐 MEDIO\n12x12 - 20 minas",
            font=("Arial", 14, "bold"),
            bg="#F39C12",
            fg="white",
            width=20,
            height=3,
            command=lambda: self.abrir_buscaminas("medio", ventana_dificultad)
        )
        btn_medio.pack(pady=10)
        
        # Botón Difícil
        btn_dificil = tk.Button(
            ventana_dificultad,
            text="😰 DIFÍCIL\n16x16 - 40 minas",
            font=("Arial", 14, "bold"),
            bg="#E74C3C",
            fg="white",
            width=20,
            height=3,
            command=lambda: self.abrir_buscaminas("dificil", ventana_dificultad)
        )
        btn_dificil.pack(pady=10)
    
    def abrir_buscaminas(self, dificultad, ventana_dificultad):
        """Abre el juego de buscaminas con la dificultad seleccionada"""
        ventana_dificultad.destroy()
        self.root.destroy()
        root = tk.Tk()
        app = BuscaminasGUI(root, dificultad)
        root.mainloop()


def mostrar_menu():
    root = tk.Tk()
    menu = MenuPrincipal(root)
    root.mainloop()


if __name__ == "__main__":
    mostrar_menu()


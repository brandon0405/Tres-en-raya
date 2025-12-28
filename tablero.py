import pygame
from config import *

class Tablero:
    def __init__(self):
        self.grid = [[0 for _ in range(TAMANO_TABLERO)] for _ in range(TAMANO_TABLERO)]
        self.celdas_llenas = 0
        #Variable para almacenar la línea ganadora
        self.linea_ganadora = None 

    def marcar_casilla(self, fila, col, jugador):
        if self.grid[fila][col] == 0:
            self.grid[fila][col] = jugador
            self.celdas_llenas += 1
            return True
        return False

    def esta_lleno(self):
        return self.celdas_llenas == TAMANO_TABLERO * TAMANO_TABLERO

    def dibujar(self, pantalla):
        # 1. Dibujar líneas de la cuadrícula
        for i in range(1, TAMANO_TABLERO):
            pygame.draw.line(pantalla, GRIS, (0, i * TAMANO_CELDA), (ANCHO_PANTALLA, i * TAMANO_CELDA), GROSOR_LINEA)
            pygame.draw.line(pantalla, GRIS, (i * TAMANO_CELDA, 0), (i * TAMANO_CELDA, ALTO_PANTALLA), GROSOR_LINEA)

        # 2. Dibujar las figuras (X y O)
        for fila in range(TAMANO_TABLERO):
            for col in range(TAMANO_TABLERO):
                if self.grid[fila][col] == 1:
                    self._dibujar_x(pantalla, col, fila)
                elif self.grid[fila][col] == 2:
                    self._dibujar_o(pantalla, col, fila)

        # 3. --- DIBUJAR LA LÍNEA DE VICTORIA ---
        # Solo entra aquí si 'self.linea_ganadora' tiene datos (no es None)
        if self.linea_ganadora:
            inicio, fin = self.linea_ganadora
            # Dibuja una línea encima de todo lo demás
            pygame.draw.line(pantalla, AMARILLO, inicio, fin, GROSOR_GANADOR)

    def _dibujar_x(self, pantalla, col, fila):
        offset = 50
        start_pos = (col * TAMANO_CELDA + offset, fila * TAMANO_CELDA + offset)
        end_pos = (col * TAMANO_CELDA + TAMANO_CELDA - offset, fila * TAMANO_CELDA + TAMANO_CELDA - offset)
        pygame.draw.line(pantalla, AZUL, start_pos, end_pos, GROSOR_FIGURA)
        
        start_pos2 = (col * TAMANO_CELDA + offset, fila * TAMANO_CELDA + TAMANO_CELDA - offset)
        end_pos2 = (col * TAMANO_CELDA + TAMANO_CELDA - offset, fila * TAMANO_CELDA + offset)
        pygame.draw.line(pantalla, AZUL, start_pos2, end_pos2, GROSOR_FIGURA)

    def _dibujar_o(self, pantalla, col, fila):
        centro = (int(col * TAMANO_CELDA + TAMANO_CELDA // 2), int(fila * TAMANO_CELDA + TAMANO_CELDA // 2))
        radio = TAMANO_CELDA // 3
        pygame.draw.circle(pantalla, ROJO, centro, radio, GROSOR_FIGURA)

    # ---------------------------------------------------------
    # LÓGICA PARA DETECTAR Y CALCULAR LA LÍNEA
    # ---------------------------------------------------------
    def verificar_victoria(self, jugador):
        direcciones = [
            (0, 1),  # Horizontal
            (1, 0),  # Vertical
            (1, 1),  # Diagonal Principal
            (1, -1)  # Diagonal Invertida
        ]
        
        for fila in range(TAMANO_TABLERO):
            for col in range(TAMANO_TABLERO):
                # Buscamos la primera pieza de una posible cadena
                if self.grid[fila][col] == jugador:
                    for d_fila, d_col in direcciones:
                        # Si la recursividad confirma 3 en raya...
                        if self._verificar_recursivo(fila, col, d_fila, d_col, 1, jugador):
                            
                            # --- CÁLCULO MATEMÁTICO DE LA LÍNEA ---
                            # Punto A (Inicio): Centro de la celda actual
                            x_ini = col * TAMANO_CELDA + TAMANO_CELDA // 2
                            y_ini = fila * TAMANO_CELDA + TAMANO_CELDA // 2
                            
                            # Punto B (Fin): Centro de la tercera celda en la dirección ganadora
                            # Como son 3 celdas, el final está a 2 saltos de distancia
                            fila_fin = fila + 2 * d_fila
                            col_fin = col + 2 * d_col
                            
                            x_fin = col_fin * TAMANO_CELDA + TAMANO_CELDA // 2
                            y_fin = fila_fin * TAMANO_CELDA + TAMANO_CELDA // 2

                            # Guardamos las coordenadas para que el método 'dibujar' las use
                            self.linea_ganadora = ((x_ini, y_ini), (x_fin, y_fin))
                            return True
        return False

    def _verificar_recursivo(self, fila, col, d_fila, d_col, contador, jugador):
        # Caso Base: ¡Llegamos a 3! Victoria.
        if contador == 3: 
            return True
        
        # Siguiente celda
        sig_fila = fila + d_fila
        sig_col = col + d_col

        # Verificar límites del tablero
        if not (0 <= sig_fila < TAMANO_TABLERO and 0 <= sig_col < TAMANO_TABLERO):
            return False
            
        # Si la siguiente también es del jugador, seguimos contando
        if self.grid[sig_fila][sig_col] == jugador:
            return self._verificar_recursivo(sig_fila, sig_col, d_fila, d_col, contador + 1, jugador)
            
        return False
    
    def reiniciar(self):
        # Limpia el tablero para una nueva partida
        self.grid = [[0 for _ in range(TAMANO_TABLERO)] for _ in range(TAMANO_TABLERO)]
        self.celdas_llenas = 0
        self.linea_ganadora = None
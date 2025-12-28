import pygame
import sys
import random
from config import *
from tablero import Tablero

class Juego:
    def __init__(self):
        pygame.init()
        self.pantalla = pygame.display.set_mode((ANCHO_PANTALLA, ALTO_PANTALLA))
        pygame.display.set_caption("3 en Raya")
        self.reloj = pygame.time.Clock()
        
        # Fuentes
        self.fuente_titulo = pygame.font.SysFont("Arial", 40, bold=True)   # Título más grande
        self.fuente_botones = pygame.font.SysFont("Arial", 30, bold=True)
        self.fuente_grande = pygame.font.SysFont("Arial", 50, bold=True)

        # Carga de logo
        imagen_original = pygame.image.load("logo.png").convert_alpha()
        self.logo = pygame.transform.scale(imagen_original, (200, 200))

        self.tablero = Tablero()
        
        # Estados: "modo", "bando", "juego", "game_over"
        self.estado_actual = "modo"
        
        self.juego_activo = False
        self.turno = 1
        self.jugador_cpu = 0 
        self.tiempo_para_jugar = 0
        self.mensaje_final = "" 

        # BOTONES DE MENÚ PRINCIPAL
        self.btn_izq = pygame.Rect(ANCHO_PANTALLA//2 - 210, ALTO_PANTALLA//2 + 80, 200, 100)
        self.btn_der = pygame.Rect(ANCHO_PANTALLA//2 + 10, ALTO_PANTALLA//2 + 80, 200, 100)

        # BOTONES DE GAME OVER
        self.btn_again = pygame.Rect(ANCHO_PANTALLA//2 - 250, ALTO_PANTALLA//2 - 60, 500, 60)
        self.btn_mode = pygame.Rect(ANCHO_PANTALLA//2 - 150, ALTO_PANTALLA//2 + 20, 300, 60)
        self.btn_quit = pygame.Rect(ANCHO_PANTALLA//2 - 150, ALTO_PANTALLA//2 + 100, 300, 60)

    def cambiar_turno(self):
        self.turno = 1 if self.turno == 2 else 2
        if self.jugador_cpu != 0 and self.turno == self.jugador_cpu:
            self.tiempo_para_jugar = pygame.time.get_ticks() + 1000

    def turno_computadora(self):
        vacios = []
        for f in range(TAMANO_TABLERO):
            for c in range(TAMANO_TABLERO):
                if self.tablero.grid[f][c] == 0:
                    vacios.append((f, c))
        
        if vacios:
            fila, col = random.choice(vacios)
            if self.tablero.marcar_casilla(fila, col, self.jugador_cpu):
                if self.tablero.verificar_victoria(self.jugador_cpu):
                    self._terminar_juego(f"¡Gana la CPU ({'X' if self.jugador_cpu==1 else 'O'})!")
                elif self.tablero.esta_lleno():
                    self._terminar_juego("¡Empate!")
                else:
                    self.cambiar_turno()

    def _terminar_juego(self, mensaje):
        print(mensaje)
        self.mensaje_final = mensaje
        self.estado_actual = "game_over"
        self.juego_activo = False

    # DIBUJADO DE PANTALLAS
    def dibujar_interfaz(self):
        if self.estado_actual == "modo":
            self.pantalla.fill(BLANCO)
            self._dibujar_fase_modo()
        elif self.estado_actual == "bando":
            self.pantalla.fill(BLANCO)
            self._dibujar_fase_bando()
        elif self.estado_actual == "juego":
            self.pantalla.fill(BLANCO)
            self.tablero.dibujar(self.pantalla)
        elif self.estado_actual == "game_over":
            self.pantalla.fill(BLANCO)
            self.tablero.dibujar(self.pantalla) 
            self._dibujar_game_over()

    def _dibujar_fase_modo(self):
        # 1. Título arriba del todo
        titulo = self.fuente_titulo.render("3 EN RAYA", True, COLOR_TEXTO)
        rect_titulo = titulo.get_rect(center=(ANCHO_PANTALLA//2, 50))
        self.pantalla.blit(titulo, rect_titulo)

        # 2. Logo
        rect_logo = self.logo.get_rect(center=(ANCHO_PANTALLA//2, 160))
        self.pantalla.blit(self.logo, rect_logo)
        
        # 3. Subtítulo debajo del logo
        subtitulo = self.fuente_botones.render("SELECCIONA MODO", True, COLOR_TEXTO)
        rect_sub = subtitulo.get_rect(center=(ANCHO_PANTALLA//2, 270))
        self.pantalla.blit(subtitulo, rect_sub)

        # 4. Botones
        pygame.draw.rect(self.pantalla, COLOR_BTN_MENU, self.btn_izq, border_radius=10)
        t1 = self.fuente_grande.render("1 Jug.", True, BLANCO)
        self.pantalla.blit(t1, t1.get_rect(center=self.btn_izq.center))

        pygame.draw.rect(self.pantalla, COLOR_BTN_MENU, self.btn_der, border_radius=10)
        t2 = self.fuente_grande.render("2 Jug.", True, BLANCO)
        self.pantalla.blit(t2, t2.get_rect(center=self.btn_der.center))

    def _dibujar_fase_bando(self):
        texto = self.fuente_titulo.render("¿QUIÉN EMPIEZA?", True, COLOR_TEXTO)
        self.pantalla.blit(texto, texto.get_rect(center=(ANCHO_PANTALLA//2, 150)))

        pygame.draw.rect(self.pantalla, COLOR_BTN_X, self.btn_izq, border_radius=10)
        tx = self.fuente_grande.render("X", True, BLANCO)
        self.pantalla.blit(tx, tx.get_rect(center=self.btn_izq.center))

        pygame.draw.rect(self.pantalla, COLOR_BTN_O, self.btn_der, border_radius=10)
        to = self.fuente_grande.render("O", True, BLANCO)
        self.pantalla.blit(to, to.get_rect(center=self.btn_der.center))

    def _dibujar_game_over(self):
        superficie_transparente = pygame.Surface((ANCHO_PANTALLA, ALTO_PANTALLA))
        superficie_transparente.set_alpha(200)
        superficie_transparente.fill(BLANCO)
        self.pantalla.blit(superficie_transparente, (0,0))

        texto_msg = self.fuente_titulo.render(self.mensaje_final, True, COLOR_TEXTO)
        self.pantalla.blit(texto_msg, texto_msg.get_rect(center=(ANCHO_PANTALLA//2, ALTO_PANTALLA//2 - 120)))

        # Botones
        pygame.draw.rect(self.pantalla, COLOR_BTN_RESTART, self.btn_again, border_radius=10)
        t1 = self.fuente_botones.render("Jugar de Nuevo (Mismo Modo)", True, BLANCO)
        self.pantalla.blit(t1, t1.get_rect(center=self.btn_again.center))

        pygame.draw.rect(self.pantalla, COLOR_BTN_MENU, self.btn_mode, border_radius=10)
        t2 = self.fuente_botones.render("Cambiar Modo", True, BLANCO)
        self.pantalla.blit(t2, t2.get_rect(center=self.btn_mode.center))

        pygame.draw.rect(self.pantalla, COLOR_BTN_O, self.btn_quit, border_radius=10)
        t3 = self.fuente_botones.render("Salir del Juego", True, BLANCO)
        self.pantalla.blit(t3, t3.get_rect(center=self.btn_quit.center))

    # LÓGICA DE EVENTOS
    def manejar_eventos(self):
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if evento.type == pygame.MOUSEBUTTONDOWN:
                if self.estado_actual == "modo":
                    if self.btn_izq.collidepoint(evento.pos): 
                        self.jugador_cpu = -1
                        self.estado_actual = "bando"
                    elif self.btn_der.collidepoint(evento.pos): 
                        self.jugador_cpu = 0
                        self.estado_actual = "bando"

                elif self.estado_actual == "bando":
                    if self.btn_izq.collidepoint(evento.pos): 
                        self.turno = 1
                        if self.jugador_cpu == -1: self.jugador_cpu = 2
                        self._iniciar_partida()
                    elif self.btn_der.collidepoint(evento.pos): 
                        self.turno = 1 
                        if self.jugador_cpu == -1: 
                            self.jugador_cpu = 1
                        else:
                            self.turno = 2
                        self._iniciar_partida()

                elif self.estado_actual == "juego":
                    if self.jugador_cpu != 0 and self.turno == self.jugador_cpu: continue
                    
                    mx, my = evento.pos
                    if mx > ANCHO_PANTALLA or my > ALTO_PANTALLA: continue 
                    
                    fila = int(my // TAMANO_CELDA)
                    col = int(mx // TAMANO_CELDA)

                    if self.tablero.marcar_casilla(fila, col, self.turno):
                        if self.tablero.verificar_victoria(self.turno):
                            winner = 'X' if self.turno == 1 else 'O'
                            self._terminar_juego(f"¡GANÓ EL JUGADOR {winner}!")
                        elif self.tablero.esta_lleno():
                            self._terminar_juego("¡EMPATE!")
                        else:
                            self.cambiar_turno()

                elif self.estado_actual == "game_over":
                    if self.btn_again.collidepoint(evento.pos):
                        self.tablero.reiniciar()
                        self.estado_actual = "bando"
                        if self.jugador_cpu != 0: self.jugador_cpu = -1 
                        
                    elif self.btn_mode.collidepoint(evento.pos):
                        self.tablero.reiniciar()
                        self.jugador_cpu = 0
                        self.estado_actual = "modo"

                    elif self.btn_quit.collidepoint(evento.pos):
                        pygame.quit()
                        sys.exit()

    def _iniciar_partida(self):
        self.estado_actual = "juego"
        self.juego_activo = True
        if self.jugador_cpu == 1 and self.turno == 1:
            self.tiempo_para_jugar = pygame.time.get_ticks() + 1000

    def correr(self):
        while True:
            self.manejar_eventos()
            if self.estado_actual == "juego" and self.jugador_cpu != 0 and self.turno == self.jugador_cpu:
                if pygame.time.get_ticks() >= self.tiempo_para_jugar:
                    self.turno_computadora()
            self.dibujar_interfaz()
            pygame.display.update()
            self.reloj.tick(30)
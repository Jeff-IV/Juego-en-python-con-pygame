import pygame
import Constantes
import math

class Personaje:
    def __init__(self, x, y, animaciones, energia, tipo): #X y Y son las coordenadas donde queremos que aparezca el personaje
        self.energia = energia
        self.vivo = True
        self.flip = False
        self.score = 0
        self.animaciones = animaciones
        self.frame_index = 0#imagen de la animacion que se está mostrando actualmente
        self.update_time = pygame.time.get_ticks()#aquí se almacena la hora actual (en milisegundos desde que se inicio pygame)
        self.imagen = self.animaciones[self.frame_index]
        self.forma  = self.imagen.get_rect() #CREAMOS UN RECTANGULO EN LA COORDENADA 0,0 Y CON 20px de ancho y 20px de alto
        self.forma.center = (x,y) #Movemos el rectangulo a la coordenada dada en el constructor
        self.tipo = tipo #jugador principal 1, enemigos 2
        self.golpe = False
        self.ultimo_golpe = pygame.time.get_ticks()
        
    def update(self):
        if self.energia <= 0:
            self.energia = 0
            self.vivo = False
            
        cooldown_ataque = 1000
        if self.tipo == 1:
            if self.golpe == True and pygame.time.get_ticks() - self.ultimo_golpe > cooldown_ataque:
                self.golpe = False
                
        
        cooldown_animacion = 200
        self.image = self.animaciones[self.frame_index]
        
        if pygame.time.get_ticks() - self.update_time >= cooldown_animacion:
            self.frame_index = self.frame_index + 1
            self.update_time = pygame.time.get_ticks()
            
        if self.frame_index >= len(self.animaciones):
            self.frame_index = 0
            
            
    def enemigos(self, posicion_pantalla, obstaculos_tile, jugador, exit_tile):
        clipped_line = ()
        ene_dx = 0
        ene_dy = 0 
        #reposicion de enemigos basado en la posicion de la pantalla
        self.forma.x += posicion_pantalla[0]
        self.forma.y += posicion_pantalla[1]
        
        #crear linea de vision
        linea_de_vision = ((self.forma.centerx, self.forma.centery), (jugador.forma.centerx, jugador.forma.centery))
        
        #chequear si hay obsaculos en la linea de vision del enemigo
        for obs in obstaculos_tile:
            if obs[1].clipline(linea_de_vision): #verifica si hay una colision entre la linea de vision y el obstaculo
                clipped_line = obs[1].clipline(linea_de_vision)
                
        
        
        #DISTANCIA CON EL JUGADOR 
        distancia = math.sqrt(((self.forma.centerx - jugador.forma.centerx)**2) + ((self.forma.centery - jugador.forma.centery)**2))
        
        if not clipped_line and distancia < Constantes.RANGO: #si no hay una interferencia en la linea de vision y está en rango, que me persiga
            if self.forma.centerx > jugador.forma.centerx: #mirando si el enemigos está a la derecha del jugador
                ene_dx = -Constantes.VELOCIDAD_ENEMIGO#si lo está, se moverá hacia la izquierda con una velocidad de -2
            if self.forma.centerx < jugador.forma.centerx:
                ene_dx = Constantes.VELOCIDAD_ENEMIGO
            if self.forma.centery > jugador.forma.centery: #mirando si el enemigos está a la derecha del jugador
                ene_dy = -Constantes.VELOCIDAD_ENEMIGO#si lo está, se moverá hacia la izquierda con una velocidad de -2
            if self.forma.centery < jugador.forma.centery:
                ene_dy = Constantes.VELOCIDAD_ENEMIGO
        
        self.movimiento(ene_dx, ene_dy, obstaculos_tile, exit_tile)
        
        #atacar al jugador
        if distancia < Constantes.RANGO_ATAQUE and jugador.golpe == False:
            jugador.energia -= 10
            jugador.golpe = True
            jugador.ultimo_golpe = pygame.time.get_ticks()
            
            
            
        if jugador.energia < 0:
            jugador.energia = 0
        
    
    def dibujar(self, interfaz): #Por interfaz nos referimos a en donde queremos dibujar el pj
        self.imagen = self.animaciones[self.frame_index]
        imagen_flip = pygame.transform.flip(self.imagen, self.flip, False)
        interfaz.blit(imagen_flip, self.forma)
        #pygame.draw.rect(interfaz, Constantes.COLOR_PERSONAJE, self.forma, 1) #se dibuja en la pantalal en donde se va a dibujar el rectangulo y una tupla con el color en RGB
        
        
        
        
    def movimiento(self, delta_x, delta_y, obstaculos_tile, exit_tile):
        posicion_pantalla = [0, 0]
        nivel_completado = False
        
        if delta_x < 0:
            self.flip = True
        if delta_x > 0:
            self.flip = False
            
            
        self.forma.x = self.forma.x + delta_x
        for obstaculo in obstaculos_tile:
            if obstaculo[1].colliderect(self.forma):
                if delta_x > 0: #verificando si se está moviendo hacia el lado derecho
                    self.forma.right = obstaculo[1].left
                if delta_x < 0:#verificando si se esá moviendo hacia la izquierda
                    self.forma.left = obstaculo[1].right
        
        
        
        self.forma.y = self.forma.y + delta_y
        for obstaculo in obstaculos_tile:
            if obstaculo[1].colliderect(self.forma):
                if delta_y > 0:
                    self.forma.bottom = obstaculo[1].top
                if delta_y < 0:
                    self.forma.top = obstaculo[1].bottom
        
        
        #logica que solo aplica para jugador
        if self.tipo == 1:
            if exit_tile != None:
                #cheaquear colision con el tile de salida
                if exit_tile[1].colliderect(self.forma):
                    nivel_completado = True
                    print("NIVEL COMPLETADO!!!!!")
            
            #actualizar la pantalla basado en la posicion del jugador
            #mover la camara izquierda o derecha
            if self.forma.right > (Constantes.ANCHO_VENTANA - Constantes.LIMITE_PANTALLA):
                posicion_pantalla[0] = (Constantes.ANCHO_VENTANA - Constantes.LIMITE_PANTALLA) - self.forma.right
                self.forma.right = Constantes.ANCHO_VENTANA - Constantes.LIMITE_PANTALLA
            if self.forma.left < Constantes.LIMITE_PANTALLA:
                posicion_pantalla[0] = Constantes.LIMITE_PANTALLA - self.forma.left
                self.forma.left = Constantes.LIMITE_PANTALLA
            
            #mover la camara arriba o abajo
            if self.forma.bottom > (Constantes.ALTO_VENTANA - Constantes.LIMITE_PANTALLA_ALTO):
                posicion_pantalla[1] = (Constantes.ALTO_VENTANA - Constantes.LIMITE_PANTALLA_ALTO) - self.forma.bottom
                self.forma.bottom = Constantes.ALTO_VENTANA - Constantes.LIMITE_PANTALLA_ALTO
            if self.forma.top < Constantes.LIMITE_PANTALLA_ALTO:
                posicion_pantalla[1] = Constantes.LIMITE_PANTALLA_ALTO - self.forma.top
                self.forma.top = Constantes.LIMITE_PANTALLA_ALTO
            
                
            return posicion_pantalla, nivel_completado
            
    def actualizar_coordenadas(self, tupla):
        self.forma.center = (tupla[0], tupla[1])
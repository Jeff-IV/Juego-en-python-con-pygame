import pygame
import Constantes
import math
import random


class Weapon:
    def __init__(self, imagen, imagen_balas):
        self.imagen_original = imagen
        self.imagen_balas = imagen_balas
        self.angulo = 0
        self.imagen = pygame.transform.rotate(self.imagen_original, self.angulo)
        self.forma = self.imagen.get_rect()
        self.dispara = False 
        self.ultimos_disparo = pygame.time.get_ticks()
        
    def update(self, personaje):
        disparo_cooldown = Constantes.COOLDOWN_BALAS #medio segundo
        bala = None
        self.forma.center = personaje.forma.center #centrando el arma al centro del personaje
        if personaje.flip == False:
            self.forma.x = self.forma.x + personaje.forma.width/2
            self.rotar_arma(False)
        else:
            self.forma.x = self.forma.x - personaje.forma.width/2
            self.rotar_arma(True)
            
            
        #HACER QUE LA PISTOLA SE MUEVA CON EL MOUSE
        mouse_pos = pygame.mouse.get_pos()#retorna la posición del mouse
        distancia_x = mouse_pos[0] - self.forma.centerx
        distancia_y = mouse_pos[1] - self.forma.centery
        self.angulo = -(math.degrees(math.atan2(distancia_y, distancia_x)))
        
        #ANGULOS MAXIMOS Y MINIMOS PARA QUE LA PISTOLA SE VEA BIEN
        #if self.angulo > 6.9 and personaje.flip==False:
        #    self.angulo = 6.927218126009166
        #
        #elif self.angulo > 6.9 and personaje.flip==True:
        #    self.angulo = -6.823462399033519
        #    
        #elif (self.angulo<=-6.9 and personaje.flip == False):
        #    self.angulo =-6.823462399033519
        #    
        #elif (self.angulo<=-6.9 and personaje.flip == True):
        #    self.angulo = 6.927218126009166
        
        #DETECTAR CLICLS DEL MOUSE
        if pygame.mouse.get_pressed()[0] and self.dispara == False and (pygame.time.get_ticks()-self.ultimos_disparo>=disparo_cooldown):
            bala = Bullet(self.imagen_balas, self.forma.centerx, self.forma.centery, self.angulo)
            self.dispara = True
            self.ultimos_disparo = pygame.time.get_ticks()
            
        #RESETEAR EL CLICK DEL MOUSE
        if pygame.mouse.get_pressed()[0] == False:
            self.dispara = False
        return bala
        
        
        
    def rotar_arma(self, rotar):
        if rotar == True:
            imagen_flip = pygame.transform.flip(self.imagen_original, True, False)
            self.imagen = pygame.transform.rotate(imagen_flip, self.angulo)
        else:
            imagen_flip = pygame.transform.flip(self.imagen_original, False, False)
            self.imagen = pygame.transform.rotate(imagen_flip, self.angulo)
        
    def dibujar(self, interfaz):
        self.imagen = pygame.transform.rotate(self.imagen, self.angulo)
        interfaz.blit(self.imagen, self.forma)
        #pygame.draw.rect(interfaz, Constantes.COLOR_ARMA, self.forma, 1)
        
        
    
    
class Bullet(pygame.sprite.Sprite):
    def __init__(self, image, x, y, angle):
        pygame.sprite.Sprite.__init__(self)
        self.imagen_original = image
        self.angulo = angle
        self.image = pygame.transform.rotate(self.imagen_original, self.angulo)
        self.rect = self.image.get_rect()
        self.rect.center = (x,y)
        self.delta_x = math.cos(math.radians(self.angulo))*Constantes.VELOCIDAD_BALA
        self.delta_y = -math.sin(math.radians(self.angulo))*Constantes.VELOCIDAD_BALA
        
        
    def update(self, lista_enemigos, obstaculos_tiles):
        damage = 0
        pos_damage = None
        self.rect.x = self.rect.x + self.delta_x
        self.rect.y = self.rect.y + self.delta_y
        
        #ver si las balas salieron de la pantalla
        if self.rect.right < 0 or self.rect.left > Constantes.ANCHO_VENTANA or self.rect.bottom < 0 or self.rect.top > Constantes.ALTO_VENTANA:
            self.kill()
            
        #verificar si hay colision con enemigos
        for enemigo in lista_enemigos:
            if enemigo.forma.colliderect(self.rect): #verificando si hay colision entre el enemigo y la bala
                damage = 15 + random.randint(-7, 7)
                pos_damage = enemigo.forma
                enemigo.energia -= damage
                self.kill()
                break 
            
        #verificar si hay colision con las paredes 
        for obs in obstaculos_tiles:
            if obs[1].colliderect(self.rect):
                self.kill()
                break
                
            
        return damage, pos_damage
        
    
    def dibujar(self, interfaz):
        interfaz.blit(self.image, (self.rect.centerx, self.rect.centery -int(self.image.get_height()/2)))
        #pygame.draw.rect(interfaz, Constantes.COLOR_ARMA, self.rect, 1)
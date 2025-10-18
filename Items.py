import pygame.sprite

class Item(pygame.sprite.Sprite):
    def __init__(self, x, y, item_type, animacion_list):
        pygame.sprite.Sprite.__init__(self)
        self.item_type = item_type#0=monedas , 1=pociones
        self.animacion_list = animacion_list
        self.frame_index = 0
        self.update_time = pygame.time.get_ticks()
        self.image = self.animacion_list[self.frame_index]
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        
    def update(self, posicion_pantalla, jugador):
        #reposicionar basado en el lugar de la pantalla
        self.rect.x += posicion_pantalla[0]
        self.rect.y += posicion_pantalla[1]
        
        
        cantidad = 0
        posicion = None
        cooldown_animacion = 150
        self.image = self.animacion_list[self.frame_index]
        
        if pygame.time.get_ticks() - self.update_time > cooldown_animacion:
            self.frame_index += 1
            self.update_time = pygame.time.get_ticks()
        
        if self.frame_index >= len(self.animacion_list):
            self.frame_index = 0
            
        #COMPROBANDO COLISIONES ENTRE EL JUGADOR Y EL ITEM
        if jugador.forma.colliderect(self.rect) and self.item_type == 0:
            jugador.score += 1
            cantidad = 1
            posicion = jugador.forma
            self.kill()
        elif jugador.forma.colliderect(self.rect) and self.item_type == 1:
            cantidad = 25
            posicion = jugador.forma
            if jugador.energia >= 75:
                jugador.energia = 100
            else:
                jugador.energia += 25
            self.kill()
        return cantidad, posicion
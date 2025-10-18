import Constantes
from Items import Item
from Personaje import Personaje
import pygame

obstaculos = [0, 1, 2, 5, 10, 40, 41, 45, 66, 67, 90, 91, 25, 20, 15, 51, 36]
puerta_cerrada = [66, 67, 36, 37]



class Mundo:
    def __init__(self):
        self.map_tiles = []
        self.obstaculos_tiles = []
        self.exit_tile = None
        self.lista_item = []
        self.lista_enemigos = []
        self.puertas_cerradas_tiles = []        
        
    def process_data(self, data, tile_list, item_imagenes, imagenes_enemigos):
        self.level_length = len(data)
        for y, row in enumerate(data):
            for x, tile in enumerate(row):
                image = tile_list[tile]
                image_rect = image.get_rect()
                image_x = x * Constantes.TILE_SIZE
                image_y = y * Constantes.TILE_SIZE
                image_rect.center = (image_x, image_y)
                tile_data = [image, image_rect, image_x, image_y, tile]
                #aregar tiles a obstaculos
                if tile in obstaculos:
                    self.obstaculos_tiles.append(tile_data)
                elif tile == 39 or tile == 84:
                    self.exit_tile = tile_data
                elif tile == 86:
                    moenada = Item(image_x, image_y, 0, item_imagenes[0])
                    self.lista_item.append(moenada)
                    tile_data[0] = tile_list[62]
                elif tile == 89:
                    pocion = Item(image_x, image_y, 1, item_imagenes[1])
                    self.lista_item.append(pocion)
                    tile_data[0] = tile_list[62]
                elif tile == 74:
                    avatar = Personaje(image_x, image_y, imagenes_enemigos[0], Constantes.VIDA_AVATAR, 2)
                    self.lista_enemigos.append(avatar)
                    tile_data[0] = tile_list[62]
                elif tile == 77:
                    samurai = Personaje(image_x, image_y, imagenes_enemigos[1], Constantes.VIDA_SAMURAI, 2)
                    self.lista_enemigos.append(samurai)
                    tile_data[0] = tile_list[62]
                #verificando si es una puerta
                if tile in puerta_cerrada:
                    self.puertas_cerradas_tiles.append(tile_data)
                
                elif tile == 39:
                    self.exit_tile = tile_data
                
                self.map_tiles.append(tile_data)
                
                
    def draw(self, surface):
        for tile in self.map_tiles:
            surface.blit(tile[0], tile[1])
            
    
    def cambiar_puerta(self, jugador, tile_list):
        buffer = 50
        proximidad_rect = pygame.Rect(jugador.forma.x - buffer, jugador.forma.y - buffer, jugador.forma.width + 2 * buffer, jugador.forma.height + 2 * buffer)
        for tile_data in self.map_tiles:
            image, rect, x, y, tile_type = tile_data
            if proximidad_rect.colliderect(rect):
                if tile_type in puerta_cerrada:
                    if tile_type == 36 or tile_type == 66:
                        new_tile_type = 57
                    elif tile_type == 37 or tile_type == 67:
                        new_tile_type = 58
                    
                    tile_data[-1] = new_tile_type
                    tile_data[0] = tile_list[new_tile_type]
                    
                    #eliminando el tile de la lista de colisiones (obstaculos)
                    if tile_data in self.obstaculos_tiles:
                        self.obstaculos_tiles.remove(tile_data)
                    
                    return True
        return False
    
    def update(self, posicion_pantalla):
        for tile in self.map_tiles:
            tile[2] += posicion_pantalla[0]
            tile[3] += posicion_pantalla[1]
            tile[1].center = (tile[2], tile[3])             
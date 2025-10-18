import pygame
import Constantes
from Personaje import Personaje
from Weapon import Weapon
import os
from Textos import DamageText
from Items import Item
from random import randint
from Mundo import Mundo
import csv

#FUNCIONES
def escalar_img(imagen, escala):
    w = imagen.get_width()
    h = imagen.get_height()
    nueva_imagen = pygame.transform.scale(imagen, (w*escala,h*escala))
    return nueva_imagen

#FUNCION CONTAR ELEMENTOS
def contar_elementos(directorio):
    return len(os.listdir(directorio)) #retorna una lista con todos los nombres en el directorio 

#FUNCION LISTAR NOMBRES ELEMENTOS
def nombres_carpetas(directorio):
    return os.listdir(directorio)

def pantalla_inicio():
    ventana.fill(Constantes.COLOR_MORADO)
    dibujar_texto("Brasil(o.o)", font_titulo, Constantes.COLOR_BLANCO, Constantes.ANCHO_VENTANA/2-220, Constantes.ALTO_VENTANA/2-200)
    pygame.draw.rect(ventana, Constantes.COLOR_BLANCO, boton_jugar)
    pygame.draw.rect(ventana, Constantes.COLOR_BLANCO, boton_salir)
    ventana.blit(texto_boton_jugar, (boton_jugar.x + 19, boton_jugar.y + 8))
    ventana.blit(texto_boton_salir, (boton_salir.x + 19, boton_salir.y + 8))
    pygame.display.update()

pygame.init()

#pygame mixer
pygame.mixer.init()

#INICIALIZANDO LA VENTANA 
ventana = pygame.display.set_mode((Constantes.ANCHO_VENTANA,Constantes.ALTO_VENTANA))#este scrip abre la ventana del juego con una tupla con anchura y altura

#DANDO UN NOMBRE A LA VENTANA
pygame.display.set_caption("Mi primer jogo")

#variables
posicion_pantalla = [0, 0]
nivel = 1

#FUENTES
font = pygame.font.Font("PYGAME//assets//fonts//antiquity-print.ttf", 25)
font_game_over = pygame.font.Font("PYGAME//assets//fonts//antiquity-print.ttf", 100)
font_game_over_text = font_game_over.render("Game Over", True, Constantes.COLOR_BLANCO)
font_reinicio = pygame.font.Font("PYGAME//assets//fonts//antiquity-print.ttf", 45)
texto_boton_reinicio = font_reinicio.render("Intentar de nuevo", True, Constantes.COLOR_GRIS)
font_button =  pygame.font.Font("PYGAME//assets//fonts//antiquity-print.ttf", 25)
font_button_rend = font_button.render("Press SPACEBAR", True, Constantes.COLOR_GRIS)
font_inicio = pygame.font.Font("PYGAME//assets//fonts//antiquity-print.ttf", 30)
font_titulo = pygame.font.Font("PYGAME//assets//fonts//antiquity-print.ttf", 75)



boton_jugar = pygame.Rect(Constantes.ANCHO_VENTANA/2 -100, Constantes.ALTO_VENTANA/2 - 50, 200, 50)
boton_salir = pygame.Rect(Constantes.ANCHO_VENTANA/2 -100, Constantes.ALTO_VENTANA/2 + 50, 200, 50)
texto_boton_jugar = font_inicio.render("JUGAR", True, Constantes.COLOR_NEGRO)
texto_boton_salir = font_inicio.render("SALIR", True, Constantes.COLOR_NEGRO)



#IMPORTAR IMAGENES
#Energia
corazon_vacio = pygame.image.load("PYGAME//assets//images//Items//corazon//corazon_2.png").convert_alpha()
corazon_vacio = escalar_img(corazon_vacio, Constantes.SCALA_CORAZONES)
corazon_medio = pygame.image.load("PYGAME//assets//images//Items//corazon//corazon_1.png").convert_alpha()
corazon_medio = escalar_img(corazon_medio, Constantes.SCALA_CORAZONES)
corazon_lleno = pygame.image.load("PYGAME//assets//images//Items//corazon//corazon_0.png").convert_alpha()
corazon_lleno = escalar_img(corazon_lleno, Constantes.SCALA_CORAZONES)

#PERSOANJE
animaciones = []
for i in range(8):
    img = pygame.image.load(f"PYGAME//assets//images//characters//Player//imagen_{i}.png")
    img = escalar_img(img, Constantes.SCALA_PERSONAJE)
    animaciones.append(img)
    
#ENEMIGOS
directiorio_enemigos = "PYGAME//assets//images//characters//enemies"
tipo_enemigos = nombres_carpetas(directiorio_enemigos)
animaciones_enemigos = []
for enemy in tipo_enemigos:
    lista_temp = []
    ruta_temporal = f"PYGAME//assets//images//characters//enemies//{enemy}"
    num_animaciones = contar_elementos(ruta_temporal)
    for i in range(num_animaciones):
        imagen_enemigo = pygame.image.load(f"{ruta_temporal}//{enemy}_{i}.png").convert_alpha()
        imagen_enemigo = escalar_img(imagen_enemigo, Constantes.SCALA_ENEMIGOS)
        lista_temp.append(imagen_enemigo)
    animaciones_enemigos.append(lista_temp)



#ARMA
imagen_pistola = pygame.image.load("PYGAME//assets//images//weapons//gun_0.png").convert_alpha()
imagen_pistola = escalar_img(imagen_pistola, Constantes.SCALA_PISTOLA)

#BALAS
imagen_balas = pygame.image.load("PYGAME//assets//images//weapons//bala_jh2.png").convert_alpha()
imagen_balas = escalar_img(imagen_balas, Constantes.SCALA_BALASJH)

#CARGAR IMAGENES MUNDO
tile_list = []
for x in range(contar_elementos("PYGAME//assets//images//tiles")):
    tile_image = pygame.image.load(f"PYGAME//assets//images//tiles//tile ({x+1}).png")
    tile_image = pygame.transform.scale(tile_image, (Constantes.TILE_SIZE, Constantes.TILE_SIZE))
    tile_list.append(tile_image)


#ITEMS
lista_pociones = []
for i in range(contar_elementos("PYGAME//assets//images//Items//pocion_roja")):
    pocion_roja = pygame.image.load(f"PYGAME//assets//images//Items//pocion_roja//pocion_roja_{i}.png")
    pocion_roja = escalar_img(pocion_roja, Constantes.SCALA_POCION)
    lista_pociones.append(pocion_roja)
imagenes_moneda = []
for moneda in range(contar_elementos("PYGAME//assets//images//Items//coin")):
    imagen_moneda = pygame.image.load(f"PYGAME//assets//images//Items//coin//coin_{moneda}.png")
    imagen_moneda = escalar_img(imagen_moneda, Constantes.SCALA_MONEDA)
    imagenes_moneda.append(imagen_moneda)
    
item_imagenes = [imagenes_moneda, lista_pociones]

def dibujar_texto(texto, fuente, color, x, y):
    img = fuente.render(texto, True, color)
    ventana.blit(img, (x, y))


def vida_jugador():
    c_mitad_dibujado = False
    for i in range(4):
        if jugador.energia >= (i+1)*25:
            ventana.blit(corazon_lleno, (5+i*50, 5))
        elif (jugador.energia % 25 > 0 and c_mitad_dibujado == False):
            ventana.blit(corazon_medio, (5+i*50, 5))
            c_mitad_dibujado = True
        else:
            ventana.blit(corazon_vacio, (5+i*50, 5))
            
def resetear_mundo():
    grupo_balas.empty()
    grupo_items.empty()
    grupo_textos_damage.empty()
    
    #crear lista de tile vacia
    data = []
    for filas in range(Constantes.FILAS):
        filas = [2] * Constantes.COLUMNAS
        data.append(filas)
        
    return data
    



world_data = []


for fila in range(Constantes.FILAS):
    filas = [7] * Constantes.COLUMNAS
    world_data.append(filas)

#cargar archivo con el nivel
with open(f"PYGAME//nivel_test//nivel_{nivel}.csv", newline="") as csvfile:
    reader = csv.reader(csvfile, delimiter=",")
    for x, fila in enumerate(reader):
        for y, columna in enumerate(fila):
            world_data[x][y] = int(columna)


world = Mundo()
world.process_data(world_data, tile_list, item_imagenes, animaciones_enemigos)

def dibujar_grid():
    for x in range(30):
        pygame.draw.line(ventana, Constantes.COLOR_BLANCO, (x*Constantes.TILE_SIZE, 0), (x*Constantes.TILE_SIZE, Constantes.ANCHO_VENTANA))
        pygame.draw.line(ventana, Constantes.COLOR_BLANCO, (0, x*Constantes.TILE_SIZE), (Constantes.ANCHO_VENTANA, x*Constantes.TILE_SIZE))

#CREANDO UN JUGADOR DE LA CLASE PERSONAJE
jugador = Personaje(Constantes.COORDENADAS[str(nivel)][0], Constantes.COORDENADAS[str(nivel)][1], animaciones, 20, 1)#creando un personaje dando las coordenadas donde quiero que aparezca y la imagen del personaje en png

#CREANDO UN ENEMIGO
#samurai = Personaje(400,300, animaciones_enemigos[1], 100, 2)
#avatar = Personaje (200, 300, animaciones_enemigos[0], 100, 2)
#samurai2 = Personaje(100, 250, animaciones_enemigos[1], 100, 2)

#CREANDO LISTA DE ENEMIGOS
#lista_enemigos = []
#lista_enemigos.append(samurai)
#lista_enemigos.append(avatar)
#lista_enemigos.append(samurai2)


#CREAR UN ARMA DE LA CLASE WEAPON
pistola = Weapon(imagen_pistola, imagen_balas)

#CREANDO ITEMS
#moneda_item =  Item(randint(100, Constantes.ANCHO_VENTANA-50), randint(150, Constantes.ALTO_VENTANA-50), 0, imagenes_moneda)
#moneda_item1 = Item(randint(100, Constantes.ANCHO_VENTANA-50), randint(150, Constantes.ALTO_VENTANA-50), 0, imagenes_moneda)
#moneda_item2 = Item(randint(100, Constantes.ANCHO_VENTANA-50), randint(150, Constantes.ALTO_VENTANA-50), 0, imagenes_moneda)
#moneda_item3 = Item(randint(100, Constantes.ANCHO_VENTANA-50), randint(150, Constantes.ALTO_VENTANA-50), 0, imagenes_moneda)
#pocion_roja_item = Item(randint(100, Constantes.ANCHO_VENTANA-50), randint(150, Constantes.ALTO_VENTANA-50), 1, lista_pociones)

#CREANDO UN GRUPO DE sprites
grupo_balas = pygame.sprite.Group()

#CREANDO UN GRUPO DE sprites para los textos de daño
grupo_textos_damage = pygame.sprite.Group()

#CREANDO UN GRUPO de sprites para los items
grupo_items = pygame.sprite.Group()
#añadir items desde la data del nivel
for item in world.lista_item:
    grupo_items.add(item)

#grupo_items.add(pocion_roja_item)
#grupo_items.add(moneda_item)
#grupo_items.add(moneda_item1)
#grupo_items.add(moneda_item2)
#grupo_items.add(moneda_item3)


#DEFINIR LAS VARIABLES DE MOVIMIENTO DEL JUGADOR 
mover_arriba = False
mover_abajo = False
mover_izquierda = False
mover_derecha = False

#CONTROLAR EL FRAME RATE
reloj = pygame.time.Clock()

pygame.mixer.music.load("PYGAME//assets//sounds//Elden Ring - Main Theme OST Official Soundtrack Music.mp3")
pygame.mixer.music.play(-1)


sonido_asesinar = pygame.mixer.Sound("PYGAME//assets//sounds//jh.mp3")
sonido_asesinar.set_volume(0.1)

sonido_muerte = pygame.mixer.Sound("PYGAME//assets//sounds//Pipipipi meme plantilla.mp3")
sonido_muerte.set_volume(0.1)

mostrar_inicio = True
run = True
while run:
    if mostrar_inicio == True:
        pantalla_inicio()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                if boton_jugar.collidepoint(event.pos):
                    mostrar_inicio = False
                    pygame.mixer.music.fadeout(1000)
                elif boton_salir.collidepoint(event.pos):
                    run = False
    
    else:
        #QUE VAYA A 60FPS
        reloj.tick(Constantes.FPS)
        
        
        ventana.fill(Constantes.COLOR_MORADO)#DANDO UN COLOR AL FONDO DE LA SCREEN
        
        if jugador.vivo == True:
            #dibujar_grid() #para visualizar cuadriculas
            
            #CALCULAR EL MOVIMIENTO DEL JUGADOR
            delta_x = 0
            delta_y = 0
            
            if mover_derecha == True:
                delta_x = Constantes.VELOCIDAD_JUGADOR
                
            if mover_izquierda == True:
                delta_x = -Constantes.VELOCIDAD_JUGADOR
                
            if mover_arriba == True:
                delta_y = -Constantes.VELOCIDAD_JUGADOR
                
            if mover_abajo == True:
                delta_y = Constantes.VELOCIDAD_JUGADOR
                
            #MOVIENDO AL JUGADOR
            posicion_pantalla, nivel_completado = jugador.movimiento(delta_x, delta_y, world.obstaculos_tiles, world.exit_tile)
            
            
            #ACTUALIZANDO EL MAPA
            world.update(posicion_pantalla)
            
            #ACTUALIZANDO ESTADO DEL JUGADOR
            jugador.update()
            #ACTUALIZANDO ESTADO DEL ENEMIGO
            for enemigo in world.lista_enemigos:
                enemigo.update()
            
            
            #ACTUALIZA EL ESTADO DEL ARMA
            bala = pistola.update(jugador)
            if bala != None:
                grupo_balas.add(bala)
            for balas in grupo_balas:
                damage, posicion_damage = balas.update(world.lista_enemigos, world.obstaculos_tiles)
                if damage > 0:
                    damage_text = DamageText(posicion_damage.centerx, posicion_damage.centery, str(damage), font, Constantes.COLOR_FUENTE)
                    grupo_textos_damage.add(damage_text)
                    
                
            
            
            #actualizar daño
            grupo_textos_damage.update(posicion_pantalla)
            
            #actualizar items
            for item in grupo_items:
                cantidad, pos = item.update(posicion_pantalla, jugador)
                if cantidad >0:
                    damage_text = DamageText(pos.centerx, pos.centery, str(cantidad), font, Constantes.COLOR_BLANCO)
                    grupo_textos_damage.add(damage_text)
        
        #DIBUJANDO EL MUNDO
        world.draw(ventana)
        
        
        #DIBUJANDO AL JUGADOR
        jugador.dibujar(ventana)#usamos el metodo dibujar de la clase personaje para que aparezca en pantalla
        
        #DIBUJANDO A LOS ENEMIGOS
        for enemigo in world.lista_enemigos:
            if enemigo.vivo == False:
                sonido_asesinar.play()
                world.lista_enemigos.remove(enemigo)
                
            else:
                enemigo.enemigos(posicion_pantalla, world.obstaculos_tiles, jugador, world.exit_tile)
                enemigo.dibujar(ventana)
            
        
        #DIBUJANDO EL ARMA
        pistola.dibujar(ventana)
        
        #DIBUJANDO LAS BALAS
        for balas in grupo_balas:
            balas.dibujar(ventana)
            
            
        #dibujar los corazones
        vida_jugador()
        
        #dibujar textos
        grupo_textos_damage.draw(ventana)
        dibujar_texto(f"Score: {jugador.score}", font, Constantes.COLOR_SCORE, 670, 5)
        dibujar_texto(f"Nivel: {nivel}", font, Constantes.COLOR_BLANCO, Constantes.ANCHO_VENTANA/2, 5)
        
        
        #dibujar items
        grupo_items.draw(ventana)
        
        if nivel_completado == True:
            if nivel < Constantes.NIVEL_MAXIMO:
                nivel += 1
                world_data = resetear_mundo()
                #cargar archivo con el nivel
                with open(f"PYGAME//nivel_test//nivel_{nivel}.csv", newline="") as csvfile:
                    reader = csv.reader(csvfile, delimiter=",")
                    for x, fila in enumerate(reader):
                        for y, columna in enumerate(fila):
                            world_data[x][y] = int(columna)
                world = Mundo()
                world.process_data(world_data, tile_list, item_imagenes, animaciones_enemigos)
                jugador.actualizar_coordenadas(Constantes.COORDENADAS[str(nivel)])
            
        
        if jugador.vivo == False:
            ventana.fill(Constantes.COLOR_ROJO_OSCURO)
            text_rect = font_game_over_text.get_rect(center=(Constantes.ANCHO_VENTANA/2, Constantes.ALTO_VENTANA/2 - 50))
            ventana.blit(font_game_over_text, text_rect)
            boton_reinicio = pygame.Rect(Constantes.ANCHO_VENTANA/2 - 250, Constantes.ALTO_VENTANA /2 + 50, 200, 50)
            #pygame.draw.rect(ventana, Constantes.COLOR_BLANCO, boton_reinicio)
            ventana.blit(texto_boton_reinicio, boton_reinicio)
            button = pygame.Rect(Constantes.ANCHO_VENTANA/2 - 160, Constantes.ALTO_VENTANA /2 + 150, 200, 50)
            ventana.blit(font_button_rend, button)
            sonido_muerte.play()
        #RECORREMOS LA LISTA DE EVENTOS (clicks y teclas apretadas)
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT: #verificamos si el tipo de evento es un click en la X de la ventana o alt+f4
                run = False #Cerramos la ventana en la próxima iteración desdl while
                
            if evento.type == pygame.KEYDOWN: #verificamos si el tipo de evento es tocar una tecla en el teclado
                if evento.key == pygame.K_a: #verificamos si la tecla apretada fue la a
                    mover_izquierda = True
                if evento.key == pygame.K_d: #verificamos si la tecla apretada fue la d
                    mover_derecha = True
                if evento.key == pygame.K_w: #verificamos si la tecla apretada fue la w
                    mover_arriba = True
                if evento.key == pygame.K_s: #verificamos si la tecla apretada fue la s
                    mover_abajo = True
                if evento.key == pygame.K_e: #verificamos si aprieta la e en una puerta
                    if world.cambiar_puerta(jugador, tile_list):
                        print("puerta cambiada")
                if evento.key == pygame.K_SPACE:
                    if jugador.vivo == False:
                        jugador.vivo = True
                        jugador.energia = 100
                        jugador.score = 0
                        nivel = 1
                        world_data = resetear_mundo()
                        with open(f"PYGAME//nivel_test//nivel_{nivel}.csv", newline="") as csvfile:
                            reader = csv.reader(csvfile, delimiter=",")
                            for x, fila in enumerate(reader):
                                for y, columna in enumerate(fila):
                                    world_data[x][y] = int(columna)
                        world = Mundo()
                        world.process_data(world_data, tile_list, item_imagenes, animaciones_enemigos)
                        jugador.actualizar_coordenadas(Constantes.COORDENADAS[str(nivel)])
                        for item in world.lista_item:
                            grupo_items.add(item)
                        
                        
                    
                    
            #para cuando se suelte la tecla 
            if evento.type == pygame.KEYUP:
                if evento.key == pygame.K_a: #verificamos si la tecla apretada fue la a
                    mover_izquierda = False
                if evento.key == pygame.K_d: #verificamos si la tecla apretada fue la d
                    mover_derecha = False
                if evento.key == pygame.K_w: #verificamos si la tecla apretada fue la w
                    mover_arriba = False
                if evento.key == pygame.K_s: #verificamos si la tecla apretada fue la s
                    mover_abajo = False
                    
                
        pygame.display.update()#actualizamos la pantalla para que se vean los cambios hechos
    
pygame.quit()


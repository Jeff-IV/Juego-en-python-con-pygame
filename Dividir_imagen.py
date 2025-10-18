from PIL import Image 
import os

def dividir_guardar_imagen(ruta_imagen, carpeta_destino , divisiones_por_columna):
    #cargar imagen
    with Image.open(ruta_imagen) as img:
        ancho, alto = img.size
        
        #calcular numero de divisiones por fila para mantener la forma cuadrada
        tamano_cuadrado = ancho // divisiones_por_columna
        divisiones_por_fila = alto // tamano_cuadrado
        
        #crear carpeta de destino si no existe
        os.makedirs(carpeta_destino, exist_ok=True)
        
        
        #dividir y guardar cada tile
        contador = 0
        for i in range(divisiones_por_fila):
            for j in range(divisiones_por_columna):
                #coordenadas del cuadrado
                izquierda = j * tamano_cuadrado
                superior = i * tamano_cuadrado
                derecha = izquierda + tamano_cuadrado
                inferior = superior + tamano_cuadrado
                
                #cortar y guardar el cuadrado
                cuadrado = img.crop((izquierda, superior, derecha, inferior))
                nombre_archivo = f"tile ({contador+1}).png"
                cuadrado.save(os.path.join(carpeta_destino, nombre_archivo))
                contador += 1
            
dividir_guardar_imagen("PYGAME//assets//images//tiles//Dungeon_Tileset.png", "PYGAME//assets//images//tiles//", 10)